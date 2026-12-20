"""Merchant search metadata regression tests (synthetic products only)."""
import unittest
from generate_merchant_feed import merchant_title, merchant_description, merchant_product_type, canonical

class MerchantSearchTests(unittest.TestCase):
    def test_color_and_brand_are_real_and_product_name_preserved(self):
        p = {"id":"x", "sku":"CROW-TEST", "name":"Belle", "category":"Aretes", "color":"Dorado", "description":"Doble enchape."}
        self.assertEqual(merchant_title(p), "Arete Belle - Dorado - CROW")
        self.assertEqual(merchant_description(p), "Arete Belle de CROW, color dorado. Doble enchape.")
        self.assertEqual(merchant_product_type(p), "Joyas > Aretes")
        self.assertEqual(canonical(p), "https://crow.pe/aretes/arete-belle")

    def test_memories_is_jewelry_not_animal_accessory(self):
        p = {"id":"x", "sku":"CROW-COLL-006", "name":"Memories", "category":"Collares", "color":"Dorado"}
        self.assertEqual(merchant_title(p), "Collar Memories - Dorado - Recuerdo de tu mascota - CROW")
        self.assertIn("recuerdo de tu mascota", merchant_description(p))
        self.assertNotIn("personalización gratis", merchant_description(p))
        self.assertEqual(merchant_product_type(p), "Joyas > Collares")
        self.assertEqual(canonical(p), "https://crow.pe/collares/collar-memories")

    def test_pet_separate(self):
        p = {"id":"y", "name":"Test", "category":"Collares Pet", "brand_line":"crow-pet"}
        self.assertEqual(merchant_product_type(p), "Accesorios para mascotas > Collares Pet")
        self.assertNotIn("recuerdo de tu mascota", merchant_description(p))
        self.assertEqual(canonical(p), "https://crow.pe/crow-pet/collares-pet/collar-pet-test")

    def test_apparel_canonical_matches_storefront(self):
        p = {"id":"z","name":"Bird","category":"T-Shirt"}
        self.assertEqual(canonical(p), "https://crow.pe/t-shirt/t-shirt-bird")
        self.assertEqual(merchant_product_type(p), "Ropa > Polos")

    def test_titles_unique_and_no_invented_material(self):
        p = {"id":"z", "name":"Aura", "category":"Aretes", "description":"Versátil."}
        self.assertEqual(merchant_title(p), "Arete Aura - CROW")
        self.assertNotIn("acero", merchant_description(p))
        self.assertLessEqual(len(merchant_title(p)),150)
