from rest_framework import serializers
from .models import store,category,product
class storeserializer(serializers.ModelSerializer):
    class Meta:
        model = store
        fields = '__all__'
class categoryserializer(serializers.ModelSerializer):
    class Meta:
        model = category 
        fields = '__all__'
class productserializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()
    qr_code = serializers.SerializerMethodField()
    class Meta:
        model = product
        fields = '__all__'
    def get_image(self,obj):
        request = self.context.get('request')
        if obj.image:
            return request.build_absolute_uri(obj.image.url)
        return None
    def get_qr_code(self, obj):
        request = self.context.get('request')
        if obj.qr_code:
            return request.build_absolute_uri(obj.qr_code.url)
        return None