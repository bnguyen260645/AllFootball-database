"""
    This file will implement the base code to create relationships between tables,
    For example, getting all the reviews' model instances from a specific product model

    Note: we will implement this file in class in the ORM demo lecture

"""
class Relation:

    def __init__(self, model_name, foreign_key, backreference=None, lazy=True):

        self.model_name = model_name
        self.fk = foreign_key
        self.backreference = backreference
        self.lazy = lazy
        self.attribute_name = None



    def __set_name__(self, owner, name):

        self.attribute_name = name


    def __get__(self, instance, owner):
        if instance is None:
            return self

        cache = None
        if self.lazy:
            cache = Cache(self.attribute_name)
            if cache.has_model(instance):
                return cache.get_model(instance) # album instance


        model = owner.resolve_model(self.model_name)
        pk_value = getattr(instance, self.fk, None)

        if model is None or pk_value is None:
            return None

        obj_model = model.get(id=pk_value)
        if obj_model is None:
            return None

        if self.lazy and cache is not None:
            cache.add_model(instance, obj_model)

        if self.backreference:
            setattr(obj_model, self.backreference, instance)

        return obj_model

class Cache:

    def __init__(self, attribute_name ):
        self.cache_name = f"_{attribute_name}_cache"

    def add_model(self, instance, obj):
        setattr(instance, self.cache_name, obj)

    def get_model(self, instance):
        return getattr(instance, self.cache_name)

    def has_model(self, instance):
        return hasattr(instance, self.cache_name)


