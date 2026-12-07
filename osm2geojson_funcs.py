"""مولّد تلقائياً — مكتبة osm2geojson لـ APL.

مكتبة osm2geojson للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية osm2geojson، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OSM2GEOJSON_FUNCS = {
    "وسم_2_جيوجسون_مين_إلى_مولتيبوليجون": "osm2geojson.main.to_multipolygon",
    "وسم_2_جيوجسون_مين_بويلد_ريفس_فهرس": "osm2geojson.main.build_refs_index",
    "وسم_2_جيوجسون_مين_جسون_2_جيوجسون": "osm2geojson.main.json2geojson",
    "وسم_2_جيوجسون_مين_جسون_2_شابيس": "osm2geojson.main.json2shapes",
    "وسم_2_جيوجسون_مين_جلب_ريف": "osm2geojson.main.get_ref",
    "وسم_2_جيوجسون_مين_جلب_ريف_اسم": "osm2geojson.main.get_ref_name",
    "وسم_2_جيوجسون_مين_جلب_ميساج": "osm2geojson.main.get_message",
    "وسم_2_جيوجسون_مين_جلب_نود_ريف": "osm2geojson.main.get_node_ref",
    "وسم_2_جيوجسون_مين_جلب_يليمينت_بروبس": "osm2geojson.main.get_element_props",
    "وسم_2_جيوجسون_مين_خطأ": "osm2geojson.main.error",
    "وسم_2_جيوجسون_مين_ريلاتيون_إلى_شاب": "osm2geojson.main.relation_to_shape",
    "وسم_2_جيوجسون_مين_سجل_ميسينج_ميمبيرس_معلومات": "osm2geojson.main.log_missing_members_info",
    "وسم_2_جيوجسون_مين_شاب_إلى_فيتور": "osm2geojson.main.shape_to_feature",
    "وسم_2_جيوجسون_مين_فيكس_ينفاليد_بوليجون": "osm2geojson.main.fix_invalid_polygon",
    "وسم_2_جيوجسون_مين_كسمل_2_جيوجسون": "osm2geojson.main.xml2geojson",
    "وسم_2_جيوجسون_مين_كسمل_2_شابيس": "osm2geojson.main.xml2shapes",
    "وسم_2_جيوجسون_مين_كونفيرت_كوردس_إلى_ليستس": "osm2geojson.main.convert_coords_to_lists",
    "وسم_2_جيوجسون_مين_مولتيبوليجون_ريلاتيون_إلى_شاب": "osm2geojson.main.multipolygon_relation_to_shape",
    "وسم_2_جيوجسون_مين_مولتيلين_ريلاتيون_إلى_شاب": "osm2geojson.main.multiline_realation_to_shape",
    "وسم_2_جيوجسون_مين_نود_إلى_شاب": "osm2geojson.main.node_to_shape",
    "وسم_2_جيوجسون_مين_هل_استثناء": "osm2geojson.main.is_exception",
    "وسم_2_جيوجسون_مين_هل_جيوميتري_بوليجون": "osm2geojson.main.is_geometry_polygon",
    "وسم_2_جيوجسون_مين_هل_جيوميتري_بوليجون_ويثاوت_يكسيبتيونس": "osm2geojson.main.is_geometry_polygon_without_exceptions",
    "وسم_2_جيوجسون_مين_هل_سام_كوردس": "osm2geojson.main.is_same_coords",
    "وسم_2_جيوجسون_مين_وارنينج": "osm2geojson.main.warning",
    "وسم_2_جيوجسون_مين_ورينت_مولتيبوليجون": "osm2geojson.main.orient_multipolygon",
    "وسم_2_جيوجسون_مين_وي_إلى_شاب": "osm2geojson.main.way_to_shape",
    "وسم_2_جيوجسون_مين_يليمينت_إلى_شاب": "osm2geojson.main.element_to_shape",
    "وسم_2_جيوجسون_هيلبيرس_إعادة_محاولة_ريكويست_مولتي": "osm2geojson.helpers.retry_request_multi",
    "وسم_2_جيوجسون_هيلبيرس_اقرأ_بيانات_ملف": "osm2geojson.helpers.read_data_file",
    "وسم_2_جيوجسون_هيلبيرس_وفيرباس_استدعاء": "osm2geojson.helpers.overpass_call",
}

OSM2GEOJSON_CONSTS = {
    "وسم_2_جيوجسون_مين_افتراضي_AREA_KEYS_FILE": "osm2geojson.main.DEFAULT_AREA_KEYS_FILE",
    "وسم_2_جيوجسون_مين_افتراضي_بوليجون_فيتوريس_FILE": "osm2geojson.main.DEFAULT_POLYGON_FEATURES_FILE",
    "وسم_2_جيوجسون_هيلبيرس_وفيرباس": "osm2geojson.helpers.OVERPASS",
}

IMPORT_MODULES = ['osm2geojson', 'osm2geojson.helpers', 'osm2geojson.main', 'osm2geojson.parse_xml']
IMPORT_CHECK = r"(?<![\w.])(?:osm2geojson)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OSM2GEOJSON_HELP = [
    "# osm2geojson - مكتبة osm2geojson للغة APL",
]

_OSM2GEOJSON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _osm2geojson_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OSM2GEOJSON_CONSTS:
        return OSM2GEOJSON_CONSTS[word]
    if word in OSM2GEOJSON_FUNCS:
        return OSM2GEOJSON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OSM2GEOJSON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OSM2GEOJSON_TOKEN.sub(_osm2geojson_replace, text)
