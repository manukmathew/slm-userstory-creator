from transformers import AutoModelForCausalLM, AutoTokenizer

AutoTokenizer.from_pretrained("microsoft/phi-2")
AutoModelForCausalLM.from_pretrained("microsoft/phi-2")