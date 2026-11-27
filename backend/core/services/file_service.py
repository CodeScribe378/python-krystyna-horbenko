import os
from uuid import uuid1


def upload_car_photo(instance, filename:str)-> str:
    file = filename.split('.')[-1]
    if hasattr(instance, 'brand'):
        brand = instance.brand.name
    elif hasattr(instance, 'listing'):
        brand = instance.listing.brand.name
    else:
        brand = 'unknown'
    return os.path.join(brand, f'{uuid1()}.{file}')
