
import time
from concurrent.futures import ThreadPoolExecutor, TimeoutError

def execute_with_retry(tool, arguments, max_retries=3, timeout=5):
    executor = ThreadPoolExecutor(max_workers=1)
    try:
        for attempt in range(1, max_retries + 1):
            try:
                print(f"Attempt {attempt}: Executing tool...")
                future = executor.submit(tool.invoke, arguments)
                result = future.result(timeout=timeout)
                return result
            except TimeoutError:
                print(f"Attempt {attempt} timed out after {timeout} seconds.")
                if attempt == max_retries:
                    raise
                print("Retrying...")
            except ConnectionError as e:
                print(f"Attempt {attempt} failed: {e}")
                if attempt == max_retries:
                    raise
                wait_time = 2 ** (attempt - 1)
                print(f"Retrying in {wait_time} seconds...")
                time.sleep(wait_time)
    finally:
        executor.shutdown(wait=False, cancel_futures=True)
