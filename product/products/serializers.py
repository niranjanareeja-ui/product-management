from rest_framework import serializers

from . models import Category,Product

class CategorySerializer(serializers.ModelSerializer):

    class Meta :

        model = Category

        fields = '__all__'

class CategoryField(serializers.PrimaryKeyRelatedField):

    def get_attribute(self, instance):

        return getattr(instance,self.source_attrs[0])

    def to_representation(self, value):

        return CategorySerializer(value).data        

class ProductSerializer(serializers.ModelSerializer):

    brand = CategoryField(queryset=Category.objects.all())

    
    class Meta :

        model = Product

        fields = '__all__'

