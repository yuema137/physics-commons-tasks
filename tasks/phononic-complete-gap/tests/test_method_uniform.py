"""Continuous parameter guarantees and reproducibility protocol controls."""
import copy
from fractions import Fraction as F
import itertools
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'verifier'),str(ROOT/'tools')]
from exact import Budget,Invalid
from materials import parse_instance
from material_domain import parse_domain,point_instance,material_bounds,frequency_factors,COORDINATES
from check_uniform import verify_uniform
from evaluation_common import artifact_hash
import evaluate_method


def anchor_files(root):
    for name in ('structure','certificate','instance'):
        (root/(name+'.json')).write_text(json.dumps({'stub':name}))


def domain(point=False):
    return {'coordinates':list(COORDINATES),'bounds':[['1','1' if point else '2'],['1','1' if point else '3'],['-1/2','-1/2' if point else '1/3'],['-1/4','-1/4' if point else '2/5']]}


def reference():
    return {'materials':[{'density_kg_m3':1,'young_GPa':1,'poisson':'-1/2'},
                         {'density_kg_m3':1,'young_GPa':1,'poisson':'-1/4'}]}


class ParameterTests(unittest.TestCase):
    def test_range_enclosures_at_corners_and_interior(self):
        box=parse_domain(domain());enclosed=material_bounds(box)
        for values in itertools.product(*[[lo,(lo+hi)/2,hi] for lo,hi in box]):
            mats,_=parse_instance(point_instance(values))
            for (lam,mu,rho),bounds in zip(mats,enclosed):
                for value,(lo,hi) in zip((lam+2*mu/3,mu,rho),bounds):
                    self.assertLessEqual(lo,value);self.assertLessEqual(value,hi)
        lo,hi=frequency_factors(box,parse_instance(reference())[0])
        self.assertGreater(lo,0);self.assertGreaterEqual(hi,lo)

    def test_invalid_domains(self):
        for axis,bounds in ((0,['0','1']),(1,['2','1']),(2,['-1','0']),(3,['0','1/2'])):
            data=domain();data['bounds'][axis]=bounds
            with self.assertRaises(Invalid):parse_domain(data)
        data=domain();data['coordinates'].reverse()
        with self.assertRaises(Invalid):parse_domain(data)

    def test_uniform_transport_partition_and_cached_anchor(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);anchor_files(root)
            # This unit control isolates transport from the expensive continuum
            # verifier, which is exercised separately by the full uniform replay.
            result={'valid':True,'omega_interval':['1','10']}
            leaf={'reference':0,'omega_lower':'1','omega_upper':'10'}
            d=domain(point=True)
            family={'references':['.'],'cover':leaf}
            with patch('check_uniform.verify',return_value=result),patch('check_uniform.parse_instance',return_value=(parse_instance(reference())[0],{})):
                good=verify_uniform(d,family,root,Budget())
                self.assertEqual(good['uniform_relative_gap'],'18/11')
                wider=copy.deepcopy(family);wider['cover']['omega_lower']='1/2'
                with self.assertRaisesRegex(Invalid,'transport'):verify_uniform(d,wider,root,Budget())
            # A real nonzero interval is split and both closed leaves covered.
            d['bounds'][0]=['1','1001/1000']
            leaf={'reference':0,'omega_lower':'2','omega_upper':'9'}
            family['cover']={'axis':0,'split':'2001/2000','left':leaf,'right':leaf}
            with patch('check_uniform.verify',return_value=result) as verify,patch('check_uniform.parse_instance',return_value=(parse_instance(reference())[0],{})):
                good=verify_uniform(d,family,root,Budget())
                self.assertEqual(len(good['leaves']),2);self.assertEqual(verify.call_count,1)
                bad=copy.deepcopy(family);bad['cover']['split']='2'
                with self.assertRaisesRegex(Invalid,'split'):verify_uniform(d,bad,root,Budget())
                bad=copy.deepcopy(family);del bad['cover']['right']
                with self.assertRaisesRegex(Invalid,'partition'):verify_uniform(d,bad,root,Budget())

    def test_untrusted_anchor_and_path_escape(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);anchor_files(root)
            family={'references':['.'],'cover':{'reference':0,'omega_lower':1,'omega_upper':2}}
            # Real main verifier must parse the anchor, not trust a declared width.
            with self.assertRaises((Invalid,KeyError)):
                verify_uniform(domain(point=True),family,root,Budget())
            family['references']=['..']
            with self.assertRaisesRegex(Invalid,'inside'):verify_uniform(domain(),family,root,Budget())


if __name__=='__main__':unittest.main(verbosity=2)
