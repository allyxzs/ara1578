
import os,re,sys,unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from ara1578.core import analyze,demo_input,chart_svg
from ara1578.web import route,PAGE
class TestCore(unittest.TestCase):
    def test_demo_totals(self):
        r=analyze(demo_input());self.assertEqual(r["totalPaid"],151.3);self.assertEqual(r["totalOvercharge"],6.0);self.assertEqual(r["flaggedItems"],2)
    def test_coffee_flag(self):
        r=analyze(demo_input());self.assertIn("checkout_higher_than_shelf",r["items"][0]["flags"]);self.assertEqual(r["items"][0]["difference"],6.0)
    def test_discount_flag(self):
        r=analyze(demo_input());self.assertIn("discount_not_as_advertised",r["items"][2]["flags"]);self.assertEqual(r["items"][2]["expectedDiscountPrice"],31.43)
    def test_honest_discount_not_flagged(self):
        r=analyze(demo_input());self.assertEqual(r["items"][1]["flags"],[])
    def test_lower_checkout_not_overcharge(self):
        r=analyze({"items":[{"name":"A","shelfPrice":10,"checkoutPrice":9,"quantity":1}]})
        self.assertEqual(r["totalOvercharge"],0);self.assertEqual(r["flaggedItems"],0)
    def test_empty_rejected(self):
        with self.assertRaises(ValueError): analyze({"items":[]})
    def test_negative_rejected(self):
        with self.assertRaises(ValueError): analyze({"items":[{"name":"A","shelfPrice":-1,"checkoutPrice":1}]})
    def test_chart(self):
        self.assertIn("#facc15",chart_svg(analyze(demo_input())))
    def test_health_and_post(self):
        self.assertEqual(route("GET","/api/health")[0],200);self.assertIn(b"ara1578",route("GET","/api/health")[2])
        import json;self.assertEqual(route("POST","/api/check",json.dumps(demo_input()).encode())[0],200)
        self.assertEqual(route("POST","/api/check",b"{}")[0],400)
    def test_i18n_keys_equal(self):
        def keys(seg): return set(re.findall(r'"(\w+)":',seg))-{"en","pt","es"}
        en=keys(PAGE[PAGE.index('"en": {'):PAGE.index('"pt": {')]);pt=keys(PAGE[PAGE.index('"pt": {'):PAGE.index('"es": {')]);es=keys(PAGE[PAGE.index('"es": {'):PAGE.index('};const DEMO')])
        self.assertEqual(en,pt);self.assertEqual(en,es)
        for s in ("data-lang","localStorage","ara1578-lang","not legal advice"): self.assertIn(s,PAGE)
    def test_readmes(self):
        root=os.path.join(os.path.dirname(__file__),"..")
        for f in ("README.md","README.pt-BR.md","README.es.md"):
            s=open(os.path.join(root,f),encoding="utf-8").read()
            for x in ("README.pt-BR.md","README.es.md","demo.gif"): self.assertIn(x,s)
if __name__=="__main__": unittest.main()
