import runpod
import time

def handler (job):
    job_input = job['input']
    prompt = job_input.get('prompt')
    seconds = job_input.get('seconds', 0)

    
    start_time = time.perf_counter()
    time.sleep(seconds)
    end_time = time.perf_counter()

    elapsed_time = end_time - start_time
    
    return f"Runpod Serverless Elapsed time: {elapsed_time:.4f} seconds"

runpod.serverless.start({'handler': handler})

