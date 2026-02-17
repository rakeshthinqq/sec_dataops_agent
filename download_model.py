from transformers import AutoModelForCausalLM, AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("microsoft/Phi-3-mini-4k-instruct ")
model = AutoModelForCausalLM.from_pretrained("microsoft/phi-3-mini-4k-instruct")
