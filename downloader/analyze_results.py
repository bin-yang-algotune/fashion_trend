import json
import os
import glob
from collections import OrderedDict
from io import BytesIO
from pprint import pprint
from typing import List

import pandas as pd
import numpy as np
import requests
from PIL import Image

from project_path import PROJECT_ROOT_PATH


def rank_based_on_lists_profile_list(profile_list: List[str],
                                     save_combined_image: bool = True):
    """

    :param profile_list:
    :param save_combined_image:
    :return:
    Usage:
    >>> profile_list = ['masterbunnyedition_korea', 'rienda_golf', 'rufflog']
    >>> save_combined_image = True
    """
    result_list = []
    for profile in profile_list:
        profile_df = rank_based_on_likes(
            profile,
            save_combined_image=save_combined_image
        )
        result_list.append(profile_df)
    result = pd.concat(result_list)
    return result


def rank_based_on_likes(profile_name: str,
                        save_combined_image: bool = True) -> pd.DataFrame:
    """

    :param save_combined_image:
    :param profile_name:
    Usage:
    >>> profile_name = 'rienda_golf'
    >>> rank_based_on_likes(profile_name=profile_name, save_combined_image=True)
    """
    folder_base = os.path.join(
        PROJECT_ROOT_PATH, profile_name, '*.json'
    )
    json_list = glob.glob(folder_base)
    result_dict = OrderedDict()
    pic_result_dict = OrderedDict()
    saved_image_path = OrderedDict()
    for json_file in json_list:
        file_name = os.path.basename(json_file)
        split = file_name.split('.')
        file_name = '.'.join([x for x in split[:-1]])

        with open(json_file) as jd:
            d = json.load(jd)
            like_count = 0
            try:
                like_count = d['node']['iphone_struct']['like_count']
                if 'edge_sidecar_to_children' in d['node'].keys():
                    edges = d['node']['edge_sidecar_to_children']['edges']
                    image_url_list = [x['node']['display_url'] for x in edges]
                else:
                    image_url_list = [
                        d['node']['display_url']
                    ]
                save_to = None
                if save_combined_image:
                    image_path_list = glob.glob(
                        os.path.join(PROJECT_ROOT_PATH, profile_name, '{}*.jpg'.format(file_name)))
                    image_list = [Image.open(i) for i in image_path_list]
                    min_shape = sorted([(np.sum(i.size), i.size) for i in image_list])[0][1]
                    imgs_comb = np.hstack([i.resize(min_shape) for i in image_list])
                    imgs_comb = Image.fromarray(imgs_comb)
                    save_to = os.path.join(
                        PROJECT_ROOT_PATH, profile_name, 'combined_{}.jpg'.format(file_name)
                    )
                    imgs_comb.save(save_to)
                saved_image_path[file_name] = save_to

                if 'video_url' in d['node'].keys():
                    image_url_list.append(
                        d['node']['video_url']
                    )
                pic_result_dict[file_name] = image_url_list
            except Exception as e:
                print('ERROR [{}] for file [{}]'.format(e, file_name))
            result_dict[file_name] = like_count
    result_ts = pd.Series(result_dict)
    save_to_ts = pd.Series(saved_image_path)
    result_df = pd.DataFrame.from_dict(pic_result_dict, orient='index')
    result_df.columns = ['media_{}'.format(x) for x in result_df.columns]
    result_df['rank'] = result_ts
    result_df['combined_image'] = save_to_ts
    result_df = result_df.sort_values(by='rank', ascending=False)
    result_df['brand'] = profile_name
    return result_df
