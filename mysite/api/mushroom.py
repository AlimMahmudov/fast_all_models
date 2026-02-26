import joblib
from fastapi import APIRouter
from mysite.database.schema import *
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

scaler_path = BASE_DIR / 'ml' / 'scaler_mushroom.pkl'
model_path = BASE_DIR / 'ml' / 'model_mushroom.pkl'

scaler = joblib.load(scaler_path)
model = joblib.load(model_path)


mushroom_router = APIRouter(prefix="/mushroom", tags=["Mushroom"])

cap_shape_list = ['_c', '_f', '_k', '_s', '_x']
cap_surface_list = ['_g', '_s', '_y']
cap_color_list = ['_c', '_e', '_g', '_n', '_p', '_r', '_u', '_w', '_y']
bruises_list = ['_t']
odor_list = ['_c', '_f', '_l', '_m', '_n', '_p', '_s', '_y']
gill_attachment_list = ['_f']
gill_spacing_list = ['_w']
gill_size_list = ['_n']
gill_color_list = ['_e', '_g', '_h', '_k', '_n', '_o', '_p', '_r', '_u', '_w', '_y']
stalk_shape_list = ['_t']
stalk_root_list = ['_c', '_e', '_r']
stalk_surface_above_ring_list = ['_k', '_s', '_y']
stalk_surface_below_ring_list = ['_k', '_s', '_y']
stalk_color_above_ring_list = ['_c', '_e', '_g', '_n', '_o', '_p', '_w', '_y']
stalk_color_below_ring_list = ['_c', '_e', '_g', '_n', '_o', '_p', '_w', '_y']
veil_color_list = ['_o', '_w', '_y']
ring_number_list = ['_o', '_t']
ring_type_list = ['_f', '_l', '_n', '_p']
spore_print_color_list = ['_h', '_k', '_n', '_o', '_r', '_u', '_w', '_y']
population_list = ['_c', '_n', '_s', '_v', '_y']
habitat_list = ['_g', '_l', '_m', '_p', '_u', '_w']




@mushroom_router.post('/predict', response_model=dict)
async def predict(mushrooms: MushroomsSchema):
    mush_dict = mushrooms.dict()

    cap_shape = mush_dict.pop('cap_shape')
    cap_shape1_0 = [
        i if cap_shape == i else 0  for i in cap_shape_list
    ]


    cap_surface = mush_dict.pop('cap_surface')
    cap_surface1_0 = [
        i if cap_surface == i else 0  for i in cap_surface_list
    ]

    cap_color = mush_dict.pop('cap_color')
    cap_color1_0 = [
        i if cap_color == i else 0 for i in cap_color_list
    ]

    bruises = mush_dict.pop('bruises')
    bruises1_0 = [
        i if bruises == i else 0 for i in bruises_list
    ]

    odor = mush_dict.pop('odor')
    odor1_0 = [
        i if odor == i else 0 for i in odor_list
    ]

    gill_attachment = mush_dict.pop('gill_attachment')
    gill_attachment1_0 = [
        i if gill_attachment == i else 0 for i in gill_attachment_list
    ]


    gill_spacing = mush_dict.pop('gill_spacing')
    gill_spacing1_0 = [
        i if gill_spacing == i else 0 for i in gill_spacing_list
    ]

    gill_size = mush_dict.pop('gill_size')
    gill_size1_0 = [
        i if gill_size == i else 0 for i in gill_size_list
    ]

    gill_color = mush_dict.pop('gill_color')
    gill_color1_0 = [
        i if gill_color == i else 0 for i in gill_color_list
    ]

    stalk_shape = mush_dict.pop('stalk_shape')
    stalk_shape1_0 = [
        i if stalk_shape == i else 0 for i in stalk_shape_list
    ]

    stalk_root = mush_dict.pop('stalk_root')
    stalk_root1_0 = [
        i if stalk_root == i else 0 for i in stalk_root_list
    ]

    stalk_surface_above_ring = mush_dict.pop('stalk_surface_above_ring')
    stalk_surface_above_ring1_0 = [
        i if stalk_surface_above_ring == i else 0 for i in stalk_surface_above_ring_list
    ]

    stalk_surface_below_ring = mush_dict.pop('stalk_surface_below_ring')
    stalk_surface_below_ring1_0 = [
        i if stalk_surface_below_ring == i else 0 for i in stalk_surface_above_ring_list
    ]

    stalk_color_above_ring = mush_dict.pop('stalk_color_above_ring')
    stalk_color_above_ring1_0 = [
        i if stalk_color_above_ring == i else 0 for i in stalk_color_above_ring_list
    ]

    stalk_color_below_ring = mush_dict.pop('stalk_color_below_ring')
    stalk_color_below_ring1_0 = [
        i if stalk_color_below_ring == i else 0 for i in stalk_color_below_ring_list
    ]

    veil_color = mush_dict.pop('veil_color')
    veil_color1_0 = [
        i if veil_color == i else 0 for i in veil_color_list
    ]

    ring_number = mush_dict.pop('ring_number')
    ring_number1_0 = [
        i if ring_number == i else 0 for i in ring_number_list
    ]

    ring_type = mush_dict.pop('ring_type')
    ring_type1_0 = [
        i if ring_type == i else 0 for i in ring_type_list
    ]

    spore_print_color = mush_dict.pop('spore_print_color')
    spore_print_color1_0 = [
        i if spore_print_color == i else 0 for i in spore_print_color_list
    ]

    population  = mush_dict.pop('population')
    population1_0 = [
        i if population == i else 0 for i in population_list
    ]

    habitat  = mush_dict.pop('habitat')
    habitat1_0 = [
        i if habitat == i else 0 for i in habitat_list
    ]


    mushrooms_data = (list(mush_dict.values()) + cap_shape1_0 + cap_surface1_0 + cap_color1_0 +
                      bruises1_0 + odor1_0+ gill_attachment1_0+ gill_spacing1_0 + gill_size1_0 +
                      gill_color1_0 + stalk_shape1_0 + stalk_root1_0+ stalk_surface_above_ring1_0 +
                      stalk_surface_below_ring1_0 +stalk_color_above_ring1_0 + stalk_color_below_ring1_0 +
                      veil_color1_0 + ring_number1_0+ ring_type1_0 + spore_print_color1_0 +
                      population1_0 + habitat1_0)
    scaled_data = scaler.transform([mushrooms_data])
    pred = model.predict(scaled_data)[0]
    final_pred = 'Approved' if pred == 1 else 'Rejected'
    return {'answer': final_pred}



