// Real symmetric interval LDL inertia. Standard library only; no unsafe code.
// Every elementary binary64 operation is enlarged by next_down/next_up.
// No fast-math or reassociation flags may be used when compiling this source.
use std::collections::BTreeMap;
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

fn run() -> Result<(), &'static str> {
    let start = Instant::now();
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).map_err(|_| "input_read_failed")?;
    let mut it = input.split_whitespace();
    let n: usize = token(&mut it)?;
    let nnz: usize = token(&mut it)?;
    let negative_cap: usize = token(&mut it)?;
    let work_limit: u64 = token(&mut it)?;
    let milliseconds: u64 = token(&mut it)?;
    let mut rows: Vec<BTreeMap<usize,Interval>> = (0..n).map(|_| BTreeMap::new()).collect();
    for _ in 0..nnz {
        let i: usize = token(&mut it)?; let j: usize = token(&mut it)?;
        let lo: u64 = token(&mut it)?; let hi: u64 = token(&mut it)?;
        if i > j || j >= n { return Err("invalid_index"); }
        let value = Interval::checked(f64::from_bits(lo), f64::from_bits(hi))?;
        if rows[i].contains_key(&j) { return Err("duplicate_entry"); }
        rows[i].insert(j,value);
        if i != j { rows[j].insert(i,value); }
    }
    if it.next().is_some() { return Err("trailing_input"); }
    drop(it); drop(input);
    let mut negative = 0usize;
    let mut work = 0u64;
    let mut max_front = 0usize;
    let mut minimum_abs_pivot = f64::INFINITY;
    for k in 0..n {
        if start.elapsed().as_millis() > milliseconds as u128 { return Err("time_budget"); }
        let pivot = *rows[k].get(&k).unwrap_or(&ZERO);
        if pivot.hi < 0.0 {
            negative += 1;
            minimum_abs_pivot = minimum_abs_pivot.min(-pivot.hi);
        } else if pivot.lo > 0.0 {
            minimum_abs_pivot = minimum_abs_pivot.min(pivot.lo);
        } else {
            eprintln!("ambiguous pivot {} interval [{:.17e},{:.17e}]",k,pivot.lo,pivot.hi);
            return Err("uncertain_zero_pivot");
        }
        if negative > negative_cap {
            println!("{{\"protocol\":1,\"status\":\"too_many_negative\",\"negative\":{},\"pivots\":{},\"work\":{}}}",negative,k+1,work);
            return Ok(());
        }
        let neighbors: Vec<(usize,Interval)> = rows[k].range((k+1)..).map(|(i,x)|(*i,*x)).collect();
        max_front = max_front.max(neighbors.len());
        for a in 0..neighbors.len() {
            let (i, x) = neighbors[a];
            for b in a..neighbors.len() {
                let (j, y) = neighbors[b];
                work = work.checked_add(1).ok_or("work_overflow")?;
                if work > work_limit { return Err("work_budget"); }
                if work % 4096 == 0 && start.elapsed().as_millis() > milliseconds as u128 { return Err("time_budget"); }
                let product = if i == j { x.square()? } else { x.mul(y)? };
                let update = product.div(pivot)?;
                let old = *rows[i].get(&j).unwrap_or(&ZERO);
                let new = old.sub(update)?;
                if new.zero() {
                    rows[i].remove(&j);
                    if i != j { rows[j].remove(&i); }
                } else {
                    rows[i].insert(j,new);
                    if i != j { rows[j].insert(i,new); }
                }
            }
        }
        for (i,_) in neighbors { rows[i].remove(&k); }
        rows[k].clear();
    }
    println!("{{\"protocol\":1,\"status\":\"verified\",\"negative\":{},\"pivots\":{},\"work\":{},\"maximum_front\":{},\"minimum_absolute_pivot\":{:.17e},\"seconds\":{:.6}}}",
             negative,n,work,max_front,minimum_abs_pivot,start.elapsed().as_secs_f64());
    Ok(())
}

fn main() {
    if let Err(reason) = run() {
        println!("{{\"protocol\":1,\"status\":\"inconclusive\",\"reason\":\"{}\"}}",reason);
        std::process::exit(2);
    }
}
