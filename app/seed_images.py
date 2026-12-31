"""Real, freely-licensed photos for the demo seed's products (ADR 0037).

Keyed by a product's ``name_en``. Every URL is a Wikimedia Commons thumbnail,
picked for being a real, relevant photo rather than a brand asset, so the demo
does not ship anyone's product photography as its own. `_download_demo_photo`
in `app/cli.py` downloads these at seed time and falls back to a generated
placeholder for any product this dict does not cover, or if the download
fails (offline dev box, Commons unreachable from the seed environment, etc).
"""

PRODUCT_IMAGE_URLS = {
    "Lebanese Extra Virgin Olive Oil 1L": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/41/Olive_oil_bot"
        "tle_Bertolli_Riserva_Premium.jpg/960px-Olive_oil_bottle_Bertolli_Riser"
        "va_Premium.jpg"
    ),
    "Lebanese Extra Virgin Olive Oil": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/41/Olive_oil_bot"
        "tle_Bertolli_Riserva_Premium.jpg/960px-Olive_oil_bottle_Bertolli_Riser"
        "va_Premium.jpg"
    ),
    "Baklava Assortment (12 pcs)": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/8f/Baklava_-_Tur"
        "kish_special%2C_80-ply.JPEG/960px-Baklava_-_Turkish_special%2C_80-ply."
        "JPEG"
    ),
    "Arabic Coffee with Cardamom 250g": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/b/b0/Palestinian_w"
        "omen_grinding_coffee_beans.jpg/960px-Palestinian_women_grinding_coffee"
        "_beans.jpg"
    ),
    "Pomegranate Molasses 500ml": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/f/fa/Pomegranate_f"
        "ruit_-_whole_and_piece_with_arils.jpg/960px-Pomegranate_fruit_-_whole_"
        "and_piece_with_arils.jpg"
    ),
    "Orange Blossom Water 300ml": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/b/bd/Orange_Blosso"
        "m.JPG/960px-Orange_Blossom.JPG"
    ),
    "Tahini 400g": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/5/50/Tahini_with_o"
        "il.JPG/960px-Tahini_with_oil.JPG"
    ),
    "Mixed Nuts Roasted 500g": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/95/CSIRO_Science"
        "Image_3083_CSIRO_has_identified_the_ideal_macadamia_preferred_by_consu"
        "mers.jpg/960px-CSIRO_ScienceImage_3083_CSIRO_has_identified_the_ideal_"
        "macadamia_preferred_by_consumers.jpg"
    ),
    "Kishk 400g": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/5/51/Kashk_e_Badam"
        "jan.jpg/960px-Kashk_e_Badamjan.jpg"
    ),
    "Village Labneh 500g": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/d/da/Labneh_%28519"
        "6911587%29.jpg/960px-Labneh_%285196911587%29.jpg"
    ),
    "Makdous in Olive Oil 750g": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/0/07/Makdous.jpg/9"
        "60px-Makdous.jpg"
    ),
    "Mountain Honey 500g": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/24/Three_French_"
        "monofloral_honey_jars.jpg/960px-Three_French_monofloral_honey_jars.jpg"
    ),
    "Green Freekeh 1kg": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/4f/Freekeh_with_"
        "roasted_vegetables.jpg/960px-Freekeh_with_roasted_vegetables.jpg"
    ),
    "Sumac 200g": (
        "https://upload.wikimedia.org/wikipedia/commons/7/75/Sumac.jpg"
    ),
    "Bulgur Coarse 1kg": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/b/ba/Bulgur_lose_2"
        "6022015_8675.jpg/960px-Bulgur_lose_26022015_8675.jpg"
    ),
    "Beirut Fragments": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/6a/Stack_of_book"
        "s.jpg/960px-Stack_of_books.jpg"
    ),
    "Anthology of Levantine Poetry": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/87/Old_book_bind"
        "ings.jpg/960px-Old_book_bindings.jpg"
    ),
    "Lebanese Cookery, Illustrated": (
        "https://upload.wikimedia.org/wikipedia/commons/2/2f/Mrs._Welch%27s_Coo"
        "kbook%2C_published_in_1884.jpg"
    ),
    "Cedars: A Natural History": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/2c/Cedrus_libani"
        "_subsp._atlantica_in_Ain_Leuh_commune%2C_Morocco.jpg/960px-Cedrus_liba"
        "ni_subsp._atlantica_in_Ain_Leuh_commune%2C_Morocco.jpg"
    ),
    "Pocket French-Arabic Dictionary": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/6e/Latin_diction"
        "ary.jpg/960px-Latin_dictionary.jpg"
    ),
    "Notebook, Stitched Cloth Cover": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/93/Notebook.jpg/"
        "960px-Notebook.jpg"
    ),
    "Reading Lamp, Brass Finish": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a8/William_O._Fl"
        "etcher%2C_Brass_Lamp%2C_c._1939%2C_NGA_24590.jpg/960px-William_O._Flet"
        "cher%2C_Brass_Lamp%2C_c._1939%2C_NGA_24590.jpg"
    ),
    "Embroidered Cotton Shirt": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a0/Palestine%2C_"
        "19th_century_-_Embroidered_Blouse_Front_-_1937.582_-_Cleveland_Museum_"
        "of_Art.jpg/960px-Palestine%2C_19th_century_-_Embroidered_Blouse_Front_"
        "-_1937.582_-_Cleveland_Museum_of_Art.jpg"
    ),
    "Wool Winter Scarf": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/2d/Pizzicato_Sca"
        "rf.jpg/960px-Pizzicato_Scarf.jpg"
    ),
    "Linen Summer Dress": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f1/Summer_dress_"
        "%285634765615%29.jpg/960px-Summer_dress_%285634765615%29.jpg"
    ),
    "Kufiya, Black and White": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/ae/Keffiyeh-frie"
        "ze.png/960px-Keffiyeh-frieze.png"
    ),
    "Leather Belt, Hand-Tooled": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/18/Germany_Belt-"
        "and-Buckle-02.jpg/960px-Germany_Belt-and-Buckle-02.jpg"
    ),
    "Wool Felt Slippers": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/2f/Felt_Slippers"
        "_%2820457766195%29.jpg/960px-Felt_Slippers_%2820457766195%29.jpg"
    ),
    "Hand-Loomed Cushion Cover": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e1/Isparta_museu"
        "m_Interior._Late-Ottoman_traditional_urban_style%2C_around_1900_4943.j"
        "pg/960px-Isparta_museum_Interior._Late-Ottoman_traditional_urban_style"
        "%2C_around_1900_4943.jpg"
    ),
    "Solar Power Bank 20000mAh": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/75/Portable_powe"
        "r_bank.jpg/960px-Portable_power_bank.jpg"
    ),
    "LED Rechargeable Lantern": (
        "https://upload.wikimedia.org/wikipedia/commons/4/4a/Lantern_Hill_campi"
        "ng_-_geograph.org.uk_-_5753306.jpg"
    ),
    "USB-C Fast Charger 45W": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/4a/Silicon_vs_Ga"
        "N_30W_USB-C_chargers.jpg/960px-Silicon_vs_GaN_30W_USB-C_chargers.jpg"
    ),
    "Bluetooth Speaker, Water Resistant": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/67/JBL_Flip_3_bl"
        "uetooth_speaker_%28DSCF2653%29.jpg/960px-JBL_Flip_3_bluetooth_speaker_"
        "%28DSCF2653%29.jpg"
    ),
    "Voltage Stabiliser 1000VA": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/ad/Faratel_6KW_v"
        "oltage_stabilizer_trans_IO.jpg/960px-Faratel_6KW_voltage_stabilizer_tr"
        "ans_IO.jpg"
    ),
    "Wired Earphones with Microphone": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1d/Earphones_BW_"
        "2011-12-10_15-49-08.JPG/960px-Earphones_BW_2011-12-10_15-49-08.JPG"
    ),
    "Extension Lead, 5 Sockets": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/33/Europlug_exte"
        "nsion_cord.jpg/960px-Europlug_extension_cord.jpg"
    ),
    "LED Bulb 9W, Warm White": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a4/Low-key_photo"
        "graph_of_light_bulb%2C_Straume%2C_Norway_julesvernex2.jpg/960px-Low-ke"
        "y_photograph_of_light_bulb%2C_Straume%2C_Norway_julesvernex2.jpg"
    ),
    "Olive Oil Soap, Aleppo Style": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f7/Aleppo_soap_0"
        "1.jpg/960px-Aleppo_soap_01.jpg"
    ),
    "Rose Water Toner 200ml": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/0/0f/G%C3%BClsuyu."
        "jpg/960px-G%C3%BClsuyu.jpg"
    ),
    "Argan Hair Oil 100ml": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/10/Huile_d%27arg"
        "an_010.JPG/960px-Huile_d%27argan_010.JPG"
    ),
    "Black Seed Face Cream 50ml": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/4b/People_open_a"
        "_jar_of_cream_and_apply_skincare_indoors_during_the_day.jpg/960px-Peop"
        "le_open_a_jar_of_cream_and_apply_skincare_indoors_during_the_day.jpg"
    ),
    "Bath Salts with Laurel 600g": (
        "https://upload.wikimedia.org/wikipedia/commons/8/81/RadoxBathSalts.JPG"
    ),
    "Clay Face Mask 120g": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1d/%E5%9C%9F%E9%"
        "9D%A2.jpg/960px-%E5%9C%9F%E9%9D%A2.jpg"
    ),
    "Cushion Cover, Cedar Motif": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/46/Cushion_Cover"
        "_%28Yastik%29_MET_sf30-95-66a.jpg/960px-Cushion_Cover_%28Yastik%29_MET"
        "_sf30-95-66a.jpg"
    ),
    "Wool Floor Runner": (
        "https://upload.wikimedia.org/wikipedia/commons/0/0a/Tibetan_wool_rug_w"
        "ith_Gau_%28amulet%29_design%2C_woven_about_1900.jpg"
    ),
    "Linen Tea Towel, Pair": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/70/Dark_blue_tea"
        "_towel_stack.jpg/960px-Dark_blue_tea_towel_stack.jpg"
    ),
    "Woven Storage Basket": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/93/Hand_woven_ba"
        "sket_02.jpg/960px-Hand_woven_basket_02.jpg"
    ),
    "Wool Blanket, Single Bed": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/2f/Blanket_%28AM"
        "_2007.16.1-2%29.jpg/960px-Blanket_%28AM_2007.16.1-2%29.jpg"
    ),
    "Table Mats, Set of Four": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/0/04/PP_Raffia_Pla"
        "cemats.jpg/960px-PP_Raffia_Placemats.jpg"
    ),
    "Loom-Woven Scarf, Fine Wool": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/95/Pashmina_scar"
        "f_with_woven_elephant_design_03.jpg/960px-Pashmina_scarf_with_woven_el"
        "ephant_design_03.jpg"
    ),
    "Cezve Coffee Pot, Copper": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/0/0e/Bosnian_cezve"
        "s.jpg/960px-Bosnian_cezves.jpg"
    ),
    "Kibbeh Tray, Tinned Copper": (
        "https://upload.wikimedia.org/wikipedia/commons/1/18/Cast_Copper_Tray_M"
        "ET_VS64_228_711.jpeg"
    ),
    "Glass Tea Set, Six Cups": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/4e/Glass_of_tea_"
        "05119.jpg/960px-Glass_of_tea_05119.jpg"
    ),
    "Olive Wood Serving Board": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/9/9e/Wooden_cuttin"
        "g_board_2017.jpg/960px-Wooden_cutting_board_2017.jpg"
    ),
    "Enamel Stock Pot 8L": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1e/Cooking_pot.j"
        "pg/960px-Cooking_pot.jpg"
    ),
    "Storage Jars, Set of Three": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/34/Illuminated_w"
        "ooden_shelf_with_many_glass_jars_containing_cookies_for_sale_in_Tokyo."
        "jpg/960px-Illuminated_wooden_shelf_with_many_glass_jars_containing_coo"
        "kies_for_sale_in_Tokyo.jpg"
    ),
    "Zaatar Blend 200g": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/7/78/ZaatarbyGassa"
        "n.jpg/960px-ZaatarbyGassan.jpg"
    ),
    "Rose Jam 450g": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f5/Rose_petals_a"
        "nd_buds.jpg/960px-Rose_petals_and_buds.jpg"
    ),
    "Arabic Grammar for Beginners": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/8f/Arabic-script"
        ".png/960px-Arabic-script.png"
    ),
    "Cotton Table Runner": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/6b/Skansen_w_Mau"
        "rzycach%2C_%C5%81owicki_Park_Etnograficzny_w_Maurzycach%2C_2025%2C_SOU"
        "LinPIX%2C_KsP_208.jpg/960px-Skansen_w_Maurzycach%2C_%C5%81owicki_Park_"
        "Etnograficzny_w_Maurzycach%2C_2025%2C_SOULinPIX%2C_KsP_208.jpg"
    ),
    "Beeswax Lip Balm": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/3a/ChapStick_lip"
        "_balm.jpg/960px-ChapStick_lip_balm.jpg"
    ),
    "Cotton Wash Cloth, Pack of Three": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/e/e1/Flannel_rainb"
        "ow.jpg/960px-Flannel_rainbow.jpg"
    ),
    "Handwoven Wool Throw": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/2f/Blanket_%28AM"
        "_2007.16.1-2%29.jpg/960px-Blanket_%28AM_2007.16.1-2%29.jpg"
    ),
    "Cotton Apron, Adjustable": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/1/1a/WomanFactory1"
        "940s.jpg/960px-WomanFactory1940s.jpg"
    ),
    "Mortar and Pestle, Marble": (
        "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c0/Mortar_and_pe"
        "stle_02.jpg/960px-Mortar_and_pestle_02.jpg"
    ),
}
