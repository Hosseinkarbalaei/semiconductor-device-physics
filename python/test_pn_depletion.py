import unittest
from math import isclose,sqrt,log
from pn_depletion import compute,NA,ND,NI,VT,Q,EPS_SI

class PNDepletionTests(unittest.TestCase):
    def test_charge_balance_and_voltage(self):
        for v in [-2,-1,0,.25,.55]:
            r=compute(v)
            self.assertTrue(isclose(-r.p_charge_c_cm2,r.n_charge_c_cm2,rel_tol=1e-13))
            self.assertTrue(isclose(r.integrated_field_drop_v,r.depletion_voltage_v,rel_tol=1e-13))
    def test_same_constants_as_slide(self):
        r=compute(0)
        vbi=0.025852*log(1e16*4e16/1e20)
        expected=sqrt(2*11.7*8.854e-14/1.602e-19*(1/1e16+1/4e16)*vbi)*1e4
        self.assertAlmostEqual(r.total_width_um,expected,places=12)
        self.assertAlmostEqual(r.p_width_um/r.total_width_um,.8,places=12)
        self.assertAlmostEqual(r.n_width_um/r.total_width_um,.2,places=12)
    def test_monotonic_bias_limits(self):
        r0,rrev,rfwd=compute(),compute(-2),compute(.55)
        self.assertLess(rfwd.total_width_um,r0.total_width_um)
        self.assertLess(r0.total_width_um,rrev.total_width_um)
        self.assertLess(rrev.junction_capacitance_f_cm2,r0.junction_capacitance_f_cm2)
        self.assertLess(r0.junction_capacitance_f_cm2,rfwd.junction_capacitance_f_cm2)
    def test_symmetric_case(self):
        r=compute(0,na=1e16,nd=1e16)
        self.assertAlmostEqual(r.p_width_um,r.n_width_um,places=14)
    def test_flat_band_invalid(self):
        with self.assertRaises(ValueError):compute(compute().built_in_v)
        with self.assertRaises(ValueError):compute(0,na=-1)
        with self.assertRaises(ValueError):compute(float('nan'))

if __name__=='__main__':unittest.main()
