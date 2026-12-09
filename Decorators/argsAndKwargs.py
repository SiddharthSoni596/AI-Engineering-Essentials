
def log_and_call(func,*args,**kwargs):
    print(f"Calling {func.__name__} with args = {args} and kwargs = {kwargs}")
    return func(*args,**kwargs)

def embed_text(text,model = "gpt-4o",dimension = 256):
    return f"Embedding : {text} with {model} {dimension}d"

# result = log_and_call(embed_text,"Hello World",model="gpt-6-Astra",dimension = 312)
# print(result)

def call_llm(prompt : str,**kwargs):
    defaults = {"model":"gpt-4o","temperature":"0.2","max_tokens":1000}
    config = { **defaults , **kwargs}
    print(f"Calling prompt : {prompt}, {config['model']} with temp={config['temperature']} ")
    return config

models = ["gpt-6.1","gpt-5.1","gpt-6"]

for idx ,model in enumerate(models):
    call_llm(prompt = "call llm first ",model = model)
    call_llm(prompt="call llm second ", model=model,temperature=str(idx*0.4))
    call_llm(prompt="call llm third ", model=model,temperature=str(idx*0.4),max_tokens = 100*idx)