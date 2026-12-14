"""General material controls: exact limits, independent forms and CLI isolation."""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction as F
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'verifier'),str(ROOT/'tools')]
from materials import DEFAULT_INSTANCE,parse_instance
from elasticity import MATERIALS,bulk,materials_at,transport_factor,comparison_count,gram,lipschitz_speed2
from cr_bounds import cr_pencil,interpolation_bound
from exact import Budget,Invalid
from geometry import Mesh
from check import verify,point
from numerical import grid_mesh,Assembler
from screen_cr_bracket import sparse_forms
from test_core import constant_point


def instance(name):
    return json.loads((ROOT/'instances'/f'{name}.json').read_text())


class MaterialTests(unittest.TestCase):
    def test_normalization_and_common_unit_scaling(self):
        mats,receipt=parse_instance(DEFAULT_INSTANCE)
        self.assertEqual(mats,MATERIALS)
        self.assertEqual(mats[0][1:],(1,1))
        scaled=copy.deepcopy(DEFAULT_INSTANCE)
        for row in scaled['materials']:
            row['young_GPa']=str(F(row['young_GPa'])*123)
            row['density_kg_m3']=str(F(row['density_kg_m3'])*7)
        self.assertEqual(parse_instance(scaled)[0],mats)
        self.assertNotEqual(parse_instance(scaled)[1]['sha256'],receipt['sha256'])
        renamed=copy.deepcopy(DEFAULT_INSTANCE);renamed['materials'][0]['name']='label'
        self.assertEqual(parse_instance(renamed)[1],receipt)

    def test_admissibility_and_auxetic_inputs(self):
        mats,_=parse_instance(instance('auxetic'))
        self.assertTrue(all(m[0]<0 and m[1]>0 and bulk(m)>0 for m in mats))
        for key,value in [('density_kg_m3',0),('young_GPa',-1),('poisson','-1'),('poisson','1/2'),('poisson',0.2),('young_GPa',True)]:
            data=copy.deepcopy(DEFAULT_INSTANCE);data['materials'][0][key]=value
            with self.subTest(key=key,value=value),self.assertRaises(Invalid):parse_instance(data)
        for data in ({'materials':[]},{'materials':DEFAULT_INSTANCE['materials'],'units':'maybe'}):
            with self.assertRaises(Invalid):parse_instance(data)

    def test_bulk_shear_transport(self):
        for name in ('auxetic','near-incompressible','high-contrast'):
            mats,_=parse_instance(instance(name))
            for t0,t1 in ((F(0),F(1)),(F(1),F(0)),(F(1,3),F(2,3))):
                old,new=materials_at(t0,mats),materials_at(t1,mats)
                factor=transport_factor(t0,t1,mats)
                beta=max(new[i][2]/old[i][2] for i in range(2))
                self.assertGreater(factor,0)
                for i in range(2):
                    self.assertGreaterEqual(bulk(new[i]),factor*beta*bulk(old[i]))
                    self.assertGreaterEqual(new[i][1],factor*beta*old[i][1])

    def test_modified_form_coercivity_for_negative_lambda(self):
        for name in ('auxetic','near-incompressible','high-contrast'):
            mats,_=parse_instance(instance(name));s=min(m[1] for m in mats)/2
            for lam,mu,rho in mats:
                for g in ([[1,0,0],[0,1,0],[0,0,1]],[[0,-1,0],[1,0,0],[0,0,0]],[[1,2,3],[-2,1,0],[0,3,-2]]):
                    tr=sum(g[i][i] for i in range(3))
                    norm=sum(F(z)**2 for row in g for z in row)
                    e=[[(F(g[i][j])+g[j][i])/2 for j in range(3)] for i in range(3)]
                    en=sum(z*z for row in e for z in row)
                    b=s*norm+(lam+s)*tr*tr+2*(mu-s)*en
                    self.assertGreaterEqual(b,s*norm)
                    self.assertEqual(b-s*norm,2*(mu-s)*(en-F(tr*tr,3))+(bulk((lam,mu,rho))+s/3)*tr*tr)

    def test_independent_gram_and_cr_for_different_pairs(self):
        import numpy as np
        data=grid_mesh((1,1,1),homogeneous=True)
        for i,tet in enumerate(data['tetrahedra']):tet[-1]=i%2
        mesh=Mesh(data,Budget())
        for name in ('auxetic','near-incompressible','high-contrast'):
            mats,_=parse_instance(instance(name));asm=Assembler(mesh,materials=mats)
            fields=[mesh.field([[int(c==d) for c in range(3)] for _ in mesh.vertices],3) for d in range(3)]
            k=[F(1,3),F(1,5),F(-1,7)]
            aa,mm,_=gram(mesh,k,F(1),fields,None,None,Budget(),materials=mats)
            an,mn=asm.assemble(k)
            np.testing.assert_allclose([[float(z.re) for z in row] for row in aa],an.real,atol=1e-11)
            np.testing.assert_allclose([[float(z.re) for z in row] for row in mm],mn.real,atol=1e-12)
            s=min(m[1] for m in mats)/2
            n,entries=cr_pencil(mesh,s,F(7,10),Budget(),mats)
            ac,mc=sparse_forms(mesh,'cr',float(s),mats)
            dense=np.zeros((n,n))
            for (i,j),v in entries.items():dense[i,j]=dense[j,i]=float(v)
            np.testing.assert_allclose(dense,(ac-.7*mc).toarray(),rtol=1e-12,atol=1e-10)
            self.assertGreater(interpolation_bound(mesh,s,mats),0)
            self.assertGreater(lipschitz_speed2(mats),0)

    def test_auxetic_comparator_and_point(self):
        mesh=Mesh(grid_mesh((1,1,1),homogeneous=True),Budget())
        mats,_=parse_instance(instance('auxetic'))
        # Homogeneous A has mu/rho=1, longitudinal speed squared=3/2.
        # The first nonzero reciprocal vector has length 2pi: 3 modes below 1.
        self.assertEqual(comparison_count(mesh,[F(0)]*3,F(1),F(1),Budget(),mats),3)
        self.assertEqual(point(mesh,constant_point(mesh),3,Budget(),mats)[1:],(F(1,10),F(1)))

    def test_homogeneous_limit_and_material_injection(self):
        data=grid_mesh((1,1,1),homogeneous=True)
        result=verify(data,{'method':'homogeneous-no-gap'},Budget(),instance('identical'))
        self.assertEqual(result['relative_gap'],'0')
        for name in ('auxetic','high-contrast','epoxy-wc'):
            with self.assertRaisesRegex(Invalid,'identical'):
                verify(data,{'method':'homogeneous-no-gap'},Budget(),instance(name))
        data['materials']=instance('identical')['materials']
        with self.assertRaisesRegex(Invalid,'separate'):
            verify(data,{'method':'homogeneous-no-gap'},Budget(),instance('identical'))

    def test_cli_external_material_binding(self):
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)
            (out/'structure.json').write_text(json.dumps(grid_mesh((1,1,1),homogeneous=True)))
            (out/'certificate.json').write_text(json.dumps({'method':'homogeneous-no-gap'}))
            cmd=[sys.executable,str(ROOT/'verifier/check.py'),str(out),'--instance']
            good=subprocess.run(cmd+[str(ROOT/'instances/identical.json')],capture_output=True,text=True)
            self.assertEqual(good.returncode,0,good.stderr+good.stdout)
            self.assertEqual(json.loads(good.stdout)['material_instance'],parse_instance(instance('identical'))[1])
            bad=subprocess.run(cmd+[str(ROOT/'instances/epoxy-wc.json')],capture_output=True,text=True)
            self.assertEqual(bad.returncode,1)
            self.assertFalse(json.loads(bad.stdout)['valid'])

    def test_suite_preserves_missing_and_invalid_cases(self):
        import shutil
        with tempfile.TemporaryDirectory() as tmp:
            outputs=Path(tmp)
            shutil.copytree(ROOT/'examples/identical-materials',outputs/'identical')
            # Deliberately reuse the zero-gap certificate on an unequal pair.
            shutil.copytree(ROOT/'examples/identical-materials',outputs/'auxetic')
            run=subprocess.run([sys.executable,str(ROOT/'tools/check_material_suite.py'),
                str(ROOT/'instances/review-suite.json'),str(outputs)],capture_output=True,text=True)
            self.assertEqual(run.returncode,1,run.stderr)
            report=json.loads(run.stdout)
            self.assertEqual(report['total_cases'],5)
            self.assertEqual(report['accepted_cases'],1)
            self.assertEqual(report['positive_gap_cases'],0)
            rows={r['case']:r for r in report['results']}
            self.assertFalse(rows['auxetic']['valid'])
            self.assertEqual(rows['high-contrast']['status'],'missing-output')

    def test_auxetic_compliance_against_independent_quadrature(self):
        import numpy as np
        mesh=Mesh(grid_mesh((2,1,1),homogeneous=True),Budget())
        mats,_=parse_instance(instance('auxetic'))
        # Phase B is present, so both negative-lambda compliance tensors enter.
        data=grid_mesh((2,1,1),homogeneous=True)
        for i,tet in enumerate(data['tetrahedra']):tet[-1]=i%2
        mesh=Mesh(data,Budget())
        k=[F(1,7),F(-2,9),F(1,5)];t=F(3,7);gamma=F(3)
        asm=Assembler(mesh,materials=mats);n=asm.nodes
        u=np.array([((r%7)-3)/10+1j*((r%5)-2)/10 for r in range(3*n)])
        stress=np.array([((r%9)-4)/10+1j*((r%7)-3)/10 for r in range(6*n)])
        us=[mesh.field(asm.nodal_field(u,3,digits=1),3)]
        ss=[mesh.field(asm.nodal_field(stress,6,digits=1),6)]
        aa,mm,hh=gram(mesh,k,t,us,ss,gamma,Budget(),materials=mats)
        an,mn,hn,cross=asm.assemble(k,t,gamma=float(gamma))
        expected=stress.conj()@hn@stress+stress.conj()@cross@u+u.conj()@cross.conj().T@stress+u.conj()@mn@u/float(gamma)
        self.assertAlmostEqual(float(hh[0][0].re),expected.real,places=11)


if __name__=='__main__':unittest.main(verbosity=2)
