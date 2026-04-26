from problems.models import Problem, TestCase, Submission
from problems.views import run_python_code


def judge_submission(submission_id):
    submission = Submission.objects.get(id=submission_id)
    problem = submission.problem

    testcases = TestCase.objects.filter(problem=problem)

    results = []
    passed_all = True

    for tc in testcases:
        result = run_python_code(
            submission.code,
            tc.input_data
        )

        output = result["output"]
        error = result["error"]

        passed = (
            error == "" and
            output.strip() == tc.output_data.strip()
        )

        if not passed:
            passed_all = False

        results.append({
            "input": tc.input_data,
            "expected": tc.output_data,
            "output": output,
            "error": error,
            "passed": passed
        })

    submission.result = "AC" if passed_all else "WA"
    submission.save()

    return {
        "submission_id": submission.id,
        "result": submission.result,
        "details": results
    }