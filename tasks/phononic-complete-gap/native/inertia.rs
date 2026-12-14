// Real symmetric interval LDL inertia. Standard library only; no unsafe code.
// Every elementary binary64 operation is enlarged by next_down/next_up.
// No fast-math or reassociation flags may be used when compiling this source.
use std::io::{self, Read};
use std::time::Instant;

#[derive(Clone, Copy, Debug)]
struct Interval { lo: f64, hi: f64 }
const ZERO: Interval = Interval { lo: 0.0, hi: 0.0 };

impl Interval {
    fn checked(lo: f64, hi: f64) -> Result<Self, &'static str> {
        if !lo.is_finite() || !hi.is_finite() || lo > hi {
            Err("nonfinite_interval")
        } else { Ok(Self { lo, hi }) }
    }
    fn zero(self) -> bool { self.lo == 0.0 && self.hi == 0.0 }
    fn add(self, other: Self) -> Result<Self, &'static str> {
        if self.zero() { return Ok(other); }
        if other.zero() { return Ok(self); }
        Self::checked((self.lo+other.lo).next_down(),(self.hi+other.hi).next_up())
    }
    fn sub(self, other: Self) -> Result<Self, &'static str> {
        if other.zero() { return Ok(self); }
        Self::checked((self.lo-other.hi).next_down(), (self.hi-other.lo).next_up())
    }
    fn mul(self, other: Self) -> Result<Self, &'static str> {
        if self.zero() || other.zero() { return Ok(ZERO); }
        let values = [self.lo*other.lo, self.lo*other.hi, self.hi*other.lo, self.hi*other.hi];
        let lo = values.iter().copied().fold(f64::INFINITY, f64::min).next_down();
        let hi = values.iter().copied().fold(f64::NEG_INFINITY, f64::max).next_up();
        Self::checked(lo, hi)
    }
    fn square(self) -> Result<Self, &'static str> {
        if self.zero() { return Ok(ZERO); }
        let x = self.lo*self.lo; let y = self.hi*self.hi;
        let lo = if self.lo <= 0.0 && self.hi >= 0.0 { 0.0 } else { x.min(y).next_down() };
        Self::checked(lo, x.max(y).next_up())
    }
    fn div(self, other: Self) -> Result<Self, &'static str> {
        if other.lo <= 0.0 && other.hi >= 0.0 { return Err("uncertain_zero_pivot"); }
        if self.zero() { return Ok(ZERO); }
        let values = [self.lo/other.lo, self.lo/other.hi, self.hi/other.lo, self.hi/other.hi];
        let lo = values.iter().copied().fold(f64::INFINITY, f64::min).next_down();
        let hi = values.iter().copied().fold(f64::NEG_INFINITY, f64::max).next_up();
        Self::checked(lo, hi)
    }
}

fn token<T: std::str::FromStr>(it: &mut std::str::SplitWhitespace) -> Result<T, &'static str> {
    it.next().ok_or("short_input")?.parse().map_err(|_| "invalid_token")
}

fn check_float_environment()->Result<(),&'static str>{
    use std::hint::black_box;
    let one=black_box(1.0f64);
    if one+black_box(f64::EPSILON/2.0)!=1.0||one-black_box(f64::EPSILON/4.0)!=1.0{
        return Err("unsupported_rounding_mode");
    }
    let tiny=black_box(f64::from_bits(1));
    if tiny+tiny!=f64::from_bits(2)||black_box(f64::MIN_POSITIVE)*black_box(0.5)!=f64::from_bits(1u64<<51){
        return Err("unsupported_underflow_mode");
    }
    Ok(())
}

fn up_add(a:f64,b:f64)->Result<f64,&'static str>{
    if a==0.0{return Ok(b)} if b==0.0{return Ok(a)}
    let v=(a+b).next_up(); if v.is_finite(){Ok(v)}else{Err("bound_overflow")}
}
fn up_mul(a:f64,b:f64)->Result<f64,&'static str>{
    if a==0.0||b==0.0{return Ok(0.0)}
    let v=(a*b).next_up(); if v.is_finite(){Ok(v)}else{Err("bound_overflow")}
}
fn regular(x:f64,nonzero_required:bool)->Result<f64,&'static str>{
    if !x.is_finite()||x.is_subnormal()||(nonzero_required&&x==0.0){Err("nonregular_arithmetic")}else{Ok(x)}
}

// Deterministic round-to-nearest factorization, followed by an independent
// one-sided backward-error bound. There is no propagated interval solve.
fn backward_numeric(columns:&[Vec<(usize,Interval)>],parent:&[usize],sizes:&[usize],offsets:&[usize],
                    cap:usize,work_limit:u64,milliseconds:u64,shift_lower:f64,start:Instant)->Result<(),&'static str>{
    let n=columns.len();let none=usize::MAX;let total=offsets[n];
    if !shift_lower.is_finite()||shift_lower<=0.0{return Err("invalid_shift_lower_bound")}
    let mut a_norm=vec![0.0;n];let mut conversion=vec![0.0;n];
    for k in 0..n{for &(i,x) in &columns[k]{
        regular(x.lo,false)?;
        let width=if x.lo==x.hi{0.0}else{(x.hi-x.lo).next_up()};
        a_norm[i]=up_add(a_norm[i],x.lo.abs())?;conversion[i]=up_add(conversion[i],width)?;
        if i!=k{a_norm[k]=up_add(a_norm[k],x.lo.abs())?;conversion[k]=up_add(conversion[k],width)?;}
    }}
    let matrix_norm=a_norm.iter().copied().fold(0.0,f64::max);
    let conversion_norm=conversion.iter().copied().fold(0.0,f64::max);
    let mut indices=vec![0usize;total];let mut values=vec![0.0;total];
    let mut filled=vec![0usize;n];let mut diagonal=vec![0.0;n];let mut y=vec![0.0;n];
    let mut pattern=vec![0usize;n];let mut mark=vec![none;n];let mut processed=vec![none;n];let mut trail=Vec::new();
    let mut negative=0usize;let mut work=0u64;let mut min_pivot=f64::INFINITY;
    for k in 0..n{
        if start.elapsed().as_millis()>milliseconds as u128{return Err("time_budget")}
        mark[k]=k;let mut top=n;
        for &(row,x) in &columns[k]{
            // Input entries are unique; y is cleared after each sparse solve.
            if y[row]!=0.0{return Err("workspace_not_clear")}
            y[row]=x.lo;
            let mut i=row;trail.clear();
            while mark[i]!=k{trail.push(i);mark[i]=k;i=parent[i];}
            for &v in trail.iter().rev(){top-=1;pattern[top]=v;}
        }
        let mut d=y[k];y[k]=0.0;
        for p in top..n{
            let i=pattern[p];
            if processed[i]==k{return Err("duplicate_numeric_reach")}
            processed[i]=k;let yi=y[i];y[i]=0.0;let end=offsets[i]+filled[i];
            for pos in offsets[i]..end{
                let row=indices[pos];
                if row>=k||mark[row]!=k||processed[row]==k{return Err("numeric_update_outside_reach")}
                let product=regular(values[pos]*yi,values[pos]!=0.0&&yi!=0.0)?;
                y[row]=regular(y[row]-product,false)?;
                work=work.checked_add(1).ok_or("work_overflow")?;
                if work>work_limit{return Err("work_budget")}
                if work%4096==0&&start.elapsed().as_millis()>milliseconds as u128{return Err("time_budget")}
            }
            let entry=regular(yi/diagonal[i],yi!=0.0)?;
            let product=regular(entry*yi,entry!=0.0&&yi!=0.0)?;
            d=regular(d-product,false)?;
            if filled[i]>=sizes[i]{return Err("symbolic_numeric_pattern_mismatch")}
            indices[end]=k;values[end]=entry;filled[i]+=1;
        }
        if d==0.0{return Err("zero_numeric_pivot")}
        diagonal[k]=d;min_pivot=min_pivot.min(d.abs());
        if d<0.0{negative+=1;}
        if negative>cap{
            // This says the proposal failed, not that the original matrix
            // already has this many negative directions.
            println!("{{\"protocol\":1,\"status\":\"factor_negative_cap\",\"negative\":{},\"pivots\":{},\"work\":{}}}",negative,k+1,work);
            return Ok(());
        }
    }
    if filled!=sizes{return Err("incomplete_numeric_factor")}
    // Q=|L||D||L^T|. Its infinity norm is bounded using two positive sparse
    // matrix-vector products, each rounded outwards at every operation.
    let mut column_sums=vec![1.0;n];
    for i in 0..n{for pos in offsets[i]..offsets[i+1]{column_sums[i]=up_add(column_sums[i],values[pos].abs())?;}}
    let mut weighted=vec![0.0;n];for i in 0..n{weighted[i]=up_mul(diagonal[i].abs(),column_sums[i])?;}
    let mut row_bounds=weighted.clone();
    for i in 0..n{for pos in offsets[i]..offsets[i+1]{let row=indices[pos];row_bounds[row]=up_add(row_bounds[row],up_mul(values[pos].abs(),weighted[i])?)?;}}
    let product_norm=row_bounds.iter().copied().fold(0.0,f64::max);
    // Conservative dot/division analysis in docs/cell-bracket.md:
    // |A_float-LDL^T| <= gamma_(8N+16) (|A_float|+|L||D||L^T|).
    let n_upper=(n as f64).next_up();
    let m_upper=up_add(up_mul(n_upper,8.0)?,16.0)?;
    let eta=up_mul(m_upper,f64::EPSILON/2.0)?;
    if eta>=0.25{return Err("backward_error_dimension_limit")}
    let denominator=(1.0-eta).next_down();
    let gamma=(eta/denominator).next_up();
    let error_bound=up_add(conversion_norm,up_mul(gamma,up_add(matrix_norm,product_norm)?)?)?;
    if !(error_bound<shift_lower){
        println!("{{\"protocol\":1,\"status\":\"inconclusive\",\"reason\":\"backward_error_exceeds_shift\",\"negative\":{},\"pivots\":{},\"error_bound\":{:.17e},\"shift_lower\":{:.17e},\"work\":{}}}",negative,n,error_bound,shift_lower,work);
        std::process::exit(2);
    }
    println!("{{\"protocol\":1,\"status\":\"verified\",\"count_kind\":\"upper-bound\",\"negative\":{},\"pivots\":{},\"work\":{},\"factor_entries\":{},\"minimum_absolute_pivot\":{:.17e},\"matrix_norm_upper\":{:.17e},\"absolute_factor_product_norm_upper\":{:.17e},\"error_bound\":{:.17e},\"shift_lower\":{:.17e},\"seconds\":{:.6},\"algorithm\":\"one-sided-backward-error-LDL\"}}",
             negative,n,work,total,min_pivot,matrix_norm,product_norm,error_bound,shift_lower,start.elapsed().as_secs_f64());
    Ok(())
}

fn run() -> Result<(), &'static str> {
    check_float_environment()?;
    let start = Instant::now();
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).map_err(|_| "input_read_failed")?;
    let mut it = input.split_whitespace();
    let n: usize = token(&mut it)?;
    let nnz: usize = token(&mut it)?;
    let negative_cap: usize = token(&mut it)?;
    let work_limit: u64 = token(&mut it)?;
    let milliseconds: u64 = token(&mut it)?;
    let backward=std::env::args().any(|x|x=="--backward");
    let shift_lower=if backward{f64::from_bits(token::<u64>(&mut it)?)}else{0.0};
    // Input upper triangle in CSC form. A column's earlier rows are the
    // right-hand side for a sparse forward solve with previously stored L.
    let mut columns: Vec<Vec<(usize,Interval)>> = (0..n).map(|_| Vec::new()).collect();
    for _ in 0..nnz {
        let i: usize = token(&mut it)?; let j: usize = token(&mut it)?;
        let lo: u64 = token(&mut it)?; let hi: u64 = token(&mut it)?;
        if i > j || j >= n { return Err("invalid_index"); }
        let value = Interval::checked(f64::from_bits(lo), f64::from_bits(hi))?;
        columns[j].push((i,value));
    }
    if it.next().is_some() { return Err("trailing_input"); }
    drop(it); drop(input);
    for column in &mut columns {
        column.sort_unstable_by_key(|entry|entry.0);
        if column.windows(2).any(|pair|pair[0].0==pair[1].0) { return Err("duplicate_entry"); }
    }
    // Symbolic elimination tree and exact column storage counts. This is
    // an independent implementation of the standard elimination-tree LDL
    // algorithm; it does not use a numerical factorization as evidence.
    let none=usize::MAX;
    let mut parent=vec![none;n];
    let mut mark=vec![none;n];
    let mut sizes=vec![0usize;n];
    for k in 0..n {
        mark[k]=k;
        for &(row,_) in &columns[k] {
            if row==k { continue; }
            let mut i=row;
            while mark[i]!=k {
                if parent[i]==none { parent[i]=k; }
                sizes[i]=sizes[i].checked_add(1).ok_or("factor_size_overflow")?;
                mark[i]=k;
                i=parent[i];
            }
        }
    }
    let mut offsets=vec![0usize;n+1];
    for i in 0..n { offsets[i+1]=offsets[i].checked_add(sizes[i]).ok_or("factor_size_overflow")?; }
    let factor_entries=offsets[n];
    let maximum_front=sizes.iter().copied().max().unwrap_or(0);
    let mut required_work=0u128;
    for &d in &sizes{required_work=required_work.checked_add((d as u128)*(d.saturating_sub(1) as u128)/2).ok_or("work_overflow")?;}
    if std::env::args().any(|x|x=="--analyze"){
        println!("{{\"protocol\":1,\"status\":\"analysis-only\",\"dimension\":{},\"factor_entries\":{},\"maximum_front\":{},\"required_work\":{}}}",n,factor_entries,maximum_front,required_work);
        return Ok(());
    }
    if required_work>work_limit as u128{
        println!("{{\"protocol\":1,\"status\":\"inconclusive\",\"reason\":\"symbolic_work_exceeds_budget\",\"required_work\":{},\"factor_entries\":{},\"maximum_front\":{}}}",required_work,factor_entries,maximum_front);
        std::process::exit(2);
    }
    if backward{return backward_numeric(&columns,&parent,&sizes,&offsets,negative_cap,work_limit,milliseconds,shift_lower,start);}
    let mut indices=vec![0usize;factor_entries];
    let mut values=vec![ZERO;factor_entries];
    let mut filled=vec![0usize;n];
    let mut diagonal=vec![ZERO;n];
    let mut workspace=vec![ZERO;n];
    let mut pattern=vec![0usize;n];
    let mut processed=vec![none;n];
    let mut trail=Vec::new();
    mark.fill(none);
    let mut negative = 0usize;
    let mut work = 0u64;
    let mut minimum_abs_pivot = f64::INFINITY;
    for k in 0..n {
        if start.elapsed().as_millis() > milliseconds as u128 { return Err("time_budget"); }
        mark[k]=k;
        let mut top=n;
        for &(row,entry) in &columns[k] {
            workspace[row]=workspace[row].add(entry)?;
            let mut i=row;
            trail.clear();
            while mark[i]!=k {
                trail.push(i);mark[i]=k;i=parent[i];
            }
            for &v in trail.iter().rev() { top-=1;pattern[top]=v; }
        }
        let mut pivot=workspace[k];workspace[k]=ZERO;
        for p in top..n {
            let i=pattern[p];
            if processed[i]==k { return Err("duplicate_numeric_reach"); }
            processed[i]=k;
            let yi=workspace[i];workspace[i]=ZERO;
            let end=offsets[i]+filled[i];
            for pos in offsets[i]..end {
                let row=indices[pos];
                if row>=k || mark[row]!=k || processed[row]==k {
                    return Err("numeric_update_outside_reach");
                }
                workspace[row]=workspace[row].sub(values[pos].mul(yi)?)?;
                work=work.checked_add(1).ok_or("work_overflow")?;
                if work>work_limit { return Err("work_budget"); }
                if work%4096==0 && start.elapsed().as_millis()>milliseconds as u128 { return Err("time_budget"); }
            }
            let entry=yi.div(diagonal[i])?;
            pivot=pivot.sub(yi.square()?.div(diagonal[i])?)?;
            if filled[i]>=sizes[i] { return Err("symbolic_numeric_pattern_mismatch"); }
            indices[end]=k;values[end]=entry;filled[i]+=1;
        }
        diagonal[k]=pivot;
        if pivot.hi < 0.0 {
            negative += 1;
            minimum_abs_pivot = minimum_abs_pivot.min(-pivot.hi);
        } else if pivot.lo > 0.0 {
            minimum_abs_pivot = minimum_abs_pivot.min(pivot.lo);
        } else {
            println!("{{\"protocol\":1,\"status\":\"inconclusive\",\"reason\":\"uncertain_zero_pivot\",\"pivot\":{},\"pivot_interval\":[{:.17e},{:.17e}],\"negative\":{},\"work\":{},\"maximum_front\":{},\"seconds\":{:.6}}}",
                     k,pivot.lo,pivot.hi,negative,work,maximum_front,start.elapsed().as_secs_f64());
            std::process::exit(2);
        }
        if negative > negative_cap {
            println!("{{\"protocol\":1,\"status\":\"too_many_negative\",\"negative\":{},\"pivots\":{},\"work\":{}}}",negative,k+1,work);
            return Ok(());
        }
    }
    if filled!=sizes { return Err("incomplete_numeric_factor"); }
    println!("{{\"protocol\":1,\"status\":\"verified\",\"negative\":{},\"pivots\":{},\"work\":{},\"maximum_front\":{},\"factor_entries\":{},\"minimum_absolute_pivot\":{:.17e},\"seconds\":{:.6},\"algorithm\":\"left-looking-interval-LDL\"}}",
             negative,n,work,maximum_front,factor_entries,minimum_abs_pivot,start.elapsed().as_secs_f64());
    Ok(())
}

fn main() {
    if let Err(reason) = run() {
        println!("{{\"protocol\":1,\"status\":\"inconclusive\",\"reason\":\"{}\"}}",reason);
        std::process::exit(2);
    }
}
