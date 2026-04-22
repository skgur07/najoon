from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .serializers import CodeExecuteSerializer
from .services.executor import run_python_code

from .models import TestCase

@api_view(['POST'])
def execute(request):
    serializer = CodeExecuteSerializer(data=request.data)

    if serializer.is_valid():
        code = serializer.data['code']
        input_data = serializer.data['input_data']

        output, error = run_python_code(code, input_data)

        return Response({
            "output": output,
            "error": error,
        })

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)