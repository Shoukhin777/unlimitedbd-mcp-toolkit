# Created and owned by Shoukhin.
import unittest
import core
class Tests(unittest.TestCase):
    def test_rank_shared(self):
        r=core.fuse([{"id":"a","documents":["x","y"]},{"id":"b","documents":["y","z"]}])
        self.assertEqual(r["results"][0]["id"],"y")
    def test_rank_exact(self):
        r=core.fuse([{"id":"a","documents":["x"]}],1,1)
        self.assertEqual(r["results"][0]["score"],{"numerator":1,"denominator":2})
    def test_rank_duplicate(self):
        with self.assertRaises(ValueError):core.fuse([{"id":"a","documents":["x","x"]}])
    def test_fresh(self):
        s={"id":"a","sha256":"a"*64};self.assertTrue(core.freshness([s],[dict(s,model="demo")],"demo")["passed"])
    def test_stale(self):
        s={"id":"a","sha256":"a"*64};self.assertFalse(core.freshness([s],[dict(s,sha256="b"*64,model="demo")],"demo")["passed"])
    def test_missing(self):
        self.assertFalse(core.freshness([{"id":"a","sha256":"a"*64}],[],"demo")["passed"])
    def test_pack(self):
        r=core.pack(1000,200,500,[{"id":"a","source":"s","tokens":400,"score":10},{"id":"b","source":"s","tokens":200,"score":9}])
        self.assertIsInstance(r,dict)
        self.assertIn("a",str(r))
    def test_pack_invalid(self):
        with self.assertRaises(ValueError):core.pack(10,20,10,[])
