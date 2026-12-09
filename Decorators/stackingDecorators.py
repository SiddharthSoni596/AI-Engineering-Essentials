import time

from Decorators.decorators import timing
from Decorators.retryDecorator import retry


@retry(max_retries=3,delay=1,backoff=2)
@timing
def call_llm(prompt : str,**kwargs):
    defaults = {"model":"gpt-4o","temperature":"0.2","max_tokens":1000}
    config = { **defaults , **kwargs}
    print(f"Calling prompt : {prompt}, {config['model']} with temp={config['temperature']} ")
    raise ConnectionError("LLM Timeout...")


call_llm("Hi World")
