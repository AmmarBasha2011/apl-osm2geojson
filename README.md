Last updated: 2026-12-07

# مكتبة osm2geojson للغة APL

مكتبة osm2geojson للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `osm2geojson`.

## التثبيت

```
عمار مكتبة تحميل osm2geojson
```

أو من داخل مشروعك:

```apl
استورد osm2geojson
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `osm2geojson`، فلازم تكون متسطبة:

```
pip install osm2geojson
```

## الكلمات اللي بتضيفها

**34 عنصراً عربياً** (الدوال: 31، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وسم_2_جيوجسون_مين_إلى_مولتيبوليجون` | `osm2geojson.main.to_multipolygon` | دالة |
| `وسم_2_جيوجسون_مين_بويلد_ريفس_فهرس` | `osm2geojson.main.build_refs_index` | دالة |
| `وسم_2_جيوجسون_مين_جسون_2_جيوجسون` | `osm2geojson.main.json2geojson` | دالة |
| `وسم_2_جيوجسون_مين_جسون_2_شابيس` | `osm2geojson.main.json2shapes` | دالة |
| `وسم_2_جيوجسون_مين_جلب_ريف` | `osm2geojson.main.get_ref` | دالة |
| `وسم_2_جيوجسون_مين_جلب_ريف_اسم` | `osm2geojson.main.get_ref_name` | دالة |
| `وسم_2_جيوجسون_مين_جلب_ميساج` | `osm2geojson.main.get_message` | دالة |
| `وسم_2_جيوجسون_مين_جلب_نود_ريف` | `osm2geojson.main.get_node_ref` | دالة |
| `وسم_2_جيوجسون_مين_جلب_يليمينت_بروبس` | `osm2geojson.main.get_element_props` | دالة |
| `وسم_2_جيوجسون_مين_خطأ` | `osm2geojson.main.error` | دالة |
| `وسم_2_جيوجسون_مين_ريلاتيون_إلى_شاب` | `osm2geojson.main.relation_to_shape` | دالة |
| `وسم_2_جيوجسون_مين_سجل_ميسينج_ميمبيرس_معلومات` | `osm2geojson.main.log_missing_members_info` | دالة |
| `وسم_2_جيوجسون_مين_شاب_إلى_فيتور` | `osm2geojson.main.shape_to_feature` | دالة |
| `وسم_2_جيوجسون_مين_فيكس_ينفاليد_بوليجون` | `osm2geojson.main.fix_invalid_polygon` | دالة |
| `وسم_2_جيوجسون_مين_كسمل_2_جيوجسون` | `osm2geojson.main.xml2geojson` | دالة |
| `وسم_2_جيوجسون_مين_كسمل_2_شابيس` | `osm2geojson.main.xml2shapes` | دالة |
| `وسم_2_جيوجسون_مين_كونفيرت_كوردس_إلى_ليستس` | `osm2geojson.main.convert_coords_to_lists` | دالة |
| `وسم_2_جيوجسون_مين_مولتيبوليجون_ريلاتيون_إلى_شاب` | `osm2geojson.main.multipolygon_relation_to_shape` | دالة |
| `وسم_2_جيوجسون_مين_مولتيلين_ريلاتيون_إلى_شاب` | `osm2geojson.main.multiline_realation_to_shape` | دالة |
| `وسم_2_جيوجسون_مين_نود_إلى_شاب` | `osm2geojson.main.node_to_shape` | دالة |
| `وسم_2_جيوجسون_مين_هل_استثناء` | `osm2geojson.main.is_exception` | دالة |
| `وسم_2_جيوجسون_مين_هل_جيوميتري_بوليجون` | `osm2geojson.main.is_geometry_polygon` | دالة |
| `وسم_2_جيوجسون_مين_هل_جيوميتري_بوليجون_ويثاوت_يكسيبتيونس` | `osm2geojson.main.is_geometry_polygon_without_exceptions` | دالة |
| `وسم_2_جيوجسون_مين_هل_سام_كوردس` | `osm2geojson.main.is_same_coords` | دالة |
| `وسم_2_جيوجسون_مين_وارنينج` | `osm2geojson.main.warning` | دالة |
| `وسم_2_جيوجسون_مين_ورينت_مولتيبوليجون` | `osm2geojson.main.orient_multipolygon` | دالة |
| `وسم_2_جيوجسون_مين_وي_إلى_شاب` | `osm2geojson.main.way_to_shape` | دالة |
| `وسم_2_جيوجسون_مين_يليمينت_إلى_شاب` | `osm2geojson.main.element_to_shape` | دالة |
| `وسم_2_جيوجسون_هيلبيرس_إعادة_محاولة_ريكويست_مولتي` | `osm2geojson.helpers.retry_request_multi` | دالة |
| `وسم_2_جيوجسون_هيلبيرس_اقرأ_بيانات_ملف` | `osm2geojson.helpers.read_data_file` | دالة |
| `وسم_2_جيوجسون_هيلبيرس_وفيرباس_استدعاء` | `osm2geojson.helpers.overpass_call` | دالة |
| `وسم_2_جيوجسون_مين_افتراضي_AREA_KEYS_FILE` | `osm2geojson.main.DEFAULT_AREA_KEYS_FILE` | ثابت |
| `وسم_2_جيوجسون_مين_افتراضي_بوليجون_فيتوريس_FILE` | `osm2geojson.main.DEFAULT_POLYGON_FEATURES_FILE` | ثابت |
| `وسم_2_جيوجسون_هيلبيرس_وفيرباس` | `osm2geojson.helpers.OVERPASS` | ثابت |
