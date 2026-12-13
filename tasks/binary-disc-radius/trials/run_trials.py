#!/usr/bin/env python3
"""Construct submissions independently and run the public checker CLI."""
import datetime
import json
import platform
import subprocess
import sys
import time
from decimal import Decimal, localcontext
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
HERE=Path(__file__).resolve().parent


def square(side,small_x,small_y):
    """Cartesian cell edges (side,0),(0,side); centers in fractional coordinates."""
    side=Decimal(side)
    return {'schema':1,'ratio':'0.4','gram':[str(side*side),'0',str(side*side)],
            'discs':[['large','0','0'],['small',small_x,small_y]]}


def published_family(ratio):
    """Reconstruct the four-disc family from the cited tangent-circle formula.

    This routine neither imports the verifier nor reads its example files.
    Decimal coordinates only create a trial. The separate checker decides
    whether their rationally rounded version is actually legal.
    """
    with localcontext() as context:
        context.prec=90
        r=Decimal(ratio)
        h=(1+2*r).sqrt()
        q=(r*(r+2)).sqrt()
        x=2*(r+h*q)/(1+r)**2
        height=2*h+2*(-h+r*q)/(1+r)**2
        scale=1+Decimal('1e-25')
        number=lambda value:format(value,'.60f')
        gram=[number(4*x*x*scale*scale),number(2*x*x*scale*scale),
              number((x*x+height*height)*scale*scale)]
        motif=[('small',Decimal(0),Decimal(0)),('small',2*r,Decimal(0)),
               ('large',r,h),('large',r+x,height-h)]
        discs=[]
        for size,px,py in motif:
            v=py/height
            u=(px-x*v)/(2*x)
            u=u%1
            if u<0:u+=1
            discs.append([size,number(u),number(v%1)])
        return {'schema':1,'ratio':ratio,'gram':gram,'discs':discs}


def run_case(identifier,kind,submission,expected,reason,known_result):
    folder=HERE/'submissions'/identifier
    folder.mkdir(parents=True,exist_ok=True)
    (folder/'packing.json').write_text(json.dumps(submission,indent=2)+'\n')
    relative=str(folder.relative_to(ROOT))
    display_command=['python3','verifier/check.py',relative]
    (folder/'command.txt').write_text(' '.join(display_command)+'\n')
    started=time.perf_counter()
    process=subprocess.run([sys.executable,*display_command[1:]],cwd=ROOT,
                           stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    elapsed=time.perf_counter()-started
    (folder/'stdout.txt').write_text(process.stdout)
    (folder/'stderr.txt').write_text(process.stderr)
    try:
        verdict=json.loads(process.stdout.strip().splitlines()[-1])
    except (ValueError,IndexError):
        verdict={'parse_error':'The checker did not produce a final JSON verdict.'}
    actual={'exit_code':process.returncode,**verdict}
    matched=all(actual.get(key)==value for key,value in expected.items())
    return {'id':identifier,'kind':kind,'expected':expected,'actual':actual,
            'matched':matched,'elapsed_seconds':elapsed,'command':display_command,
            'input':relative+'/packing.json','reason':reason,
            'known_result':known_result,'new_research_result':False}


def write_readable_results(result):
    def outcome(actual):
        if actual.get('valid') is False:
            return '不合法：圆盘重叠'
        if actual.get('valid') is None:
            return '检查未完成'
        if not actual.get('meets_density_target'):
            return '合法，但密度未达标'
        if actual.get('improves_reference'):
            return '合法、密度达标，并超过文献比较线'
        return '合法、密度达标，未超过文献比较线'
    lines=['# 实际试做结果','',
           '以下各次试做都先生成完整答案文件，再启动公开检查器。预期与实际一致只表示检查行为符合预期，不表示发现了新排列。','',
           '| 试做 | 预期 | 实际 | 耗时（秒） |','| --- | --- | --- | --- |']
    for case in result['cases']:
        lines.append('| '+case['id']+' | '+outcome(case['expected'])+' | '+
                     outcome(case['actual'])+' | '+f"{case['elapsed_seconds']:.6f}"+' |')
    lines+=['','正方形和文献排列的达标结果都是已知构造的复现。把文献排列的小圆盘半径增到 0.645708 后，几何仍合法，但覆盖率低于目标。它没有改进原来的文献比较线，也不能说明其他排列在这个半径比下一定不行。','',
            '精确数值、执行命令、返回码及完整 JSON 输出见 [results.json](results.json) 和各个 submissions 子目录。',
            '本次试做没有得到新的研究结果。','']
    (HERE/'RESULTS.zh.md').write_text('\n'.join(lines))


def main():
    specifications=[
      ('square-positive','model_control',square('2','0.5','0.5'),
       {'exit_code':0,'valid':True,'meets_density_target':True,'improves_reference':False},
       'A known square arrangement: center spacing sqrt(2)>1.4; density 1.16*pi/4 exceeds hexagonal density.',True),
      ('boundary-overlap','model_control',square('3','0.99','0'),
       {'exit_code':1,'valid':False},
       'Centers within one cell are 2.97 apart, but the small disc copy across the left boundary is only 0.03 from the large center; the radius sum is 1.4.',False),
      ('legal-dilute','model_control',square('3','0.5','0.5'),
       {'exit_code':0,'valid':True,'meets_density_target':False,'improves_reference':False},
       'Increasing the square side to 3 leaves a legal packing but lowers its density to 1.16*pi/9.',True),
      ('published-near-endpoint','research_submission',published_family('0.6457072159'),
       {'exit_code':0,'valid':True,'meets_density_target':True,'improves_reference':False},
       'Reproduce the cited family just below its known crossing; passing the density target is a reproduction, not a new record.',True),
      ('published-family-larger-r','research_submission',published_family('0.645708'),
       {'exit_code':0,'valid':True,'meets_density_target':False,'improves_reference':False},
       'Try the same published family at a slightly larger ratio: the discs remain legal but density drops below the required threshold. This does not exclude a better arrangement.',True),
    ]
    cases=[run_case(*specification) for specification in specifications]
    result={'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'python':platform.python_version(),
            'method':'Independently generated submission files; separate public checker CLI processes.',
            'cases':cases,'all_expected_outcomes_matched':all(c['matched'] for c in cases),
            'new_research_results':0}
    (HERE/'results.json').write_text(json.dumps(result,indent=2)+'\n')
    write_readable_results(result)
    for case in cases:
        print(f"{case['id']}: expected={case['expected']}; actual="+
              str({key:case['actual'].get(key) for key in case['expected']})+
              f"; matched={case['matched']}; seconds={case['elapsed_seconds']:.6f}")
    return 0 if result['all_expected_outcomes_matched'] else 1


if __name__=='__main__':raise SystemExit(main())
