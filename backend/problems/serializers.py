from rest_framework import serializers


class CodeExecuteSerializer(serializers.Serializer):
    code = serializers.CharField()
    # input_data = serializers.CharField(required=False, default="")

    # code 만 올리면 testcase Input_data를 가져와서 out_put data랑 같은지 확인