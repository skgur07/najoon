from rest_framework import serializers


class CodeExecuteSerializer(serializers.Serializer):
    code = serializers.CharField()
    input_data = serializers.CharField(required=False, default="")