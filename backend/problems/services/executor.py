import subprocess
import tempfile
import os


def run_python_code(code: str, input_data: str):
    tmp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode='w',
            suffix='.py',
            delete=False
        ) as tmp:

            tmp.write(code)
            tmp_path = tmp.name

        result = subprocess.run(
            ['python', tmp_path],
            input=input_data,
            text=True,
            capture_output=True,
            timeout=1

        )

        output = result.stdout.strip()
        error = result.stderr.strip()

        return {
            "output": output,
            "error": error,
            "status": "OK" if not error else "RUNTIME_ERROR"
        }

    except subprocess.TimeoutExpired:
            return {
                "output": '',
                "error": "TIMEOUT",
                "status": "RUNTIME_ERROR"
            }

    finally:
        if tmp_path and os.path.exists(tmp_path):
            os.remove(tmp_path)