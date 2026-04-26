from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .serializers import CodeExecuteSerializer
from .services.executor import run_python_code

from .models import Problem, TestCase


@api_view(['GET'])
def detail(request, problem_id):

    if problem_id:
        problem = Problem.objects.get(id=problem_id)

        return Response({
            'title': problem.title,
            'description': problem.description,
            'time_limit': problem.time_limit,
            'created_at': problem.created_at,
        })

@api_view(['POST'])
def execute(request, problem_id):
    serializer = CodeExecuteSerializer(data=request.data)

    if serializer.is_valid():
        code = serializer.validated_data['code']

        # code 만 올리면 testcase Input_data를 가져와서 out_put data랑 같은지 확인
        # input_data = serializer.validated_data['input_data']

        testcases = TestCase.objects.filter(problem_id=problem_id)

        results = []

        for tc in testcases:
            result = run_python_code(
                code,
                tc.input_data
            )

            output = result["output"]
            error = result["error"]

            results.append({
                "input": tc.input_data,
                "expected": tc.output_data,
                "output": output,
                "error": error,
                "passed": output.strip() == tc.output_data.strip()
            })

        return Response({
            "results": results
        })

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)