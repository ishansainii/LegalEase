import re
import torch
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer, MarianMTModel, MarianTokenizer

class ModelManager:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ModelManager, cls).__new__(cls)
            cls._instance.initialized = False
        return cls._instance

    def initialize(self, config):
        if self.initialized:
            return
            
        print("Loading ML Models... this may take a while")
        
        # Load Summarization Model
        try:
            self.sum_model = AutoModelForSeq2SeqLM.from_pretrained(config.MODEL_PATH)
            self.sum_tokenizer = AutoTokenizer.from_pretrained(config.MODEL_PATH, use_fast=False)
            print("Summarization model loaded.")
        except Exception as e:
            print(f"Failed to load summarization model from {config.MODEL_PATH}: {e}")
            # Fallback or re-raise depending on requirements. 
            # For now, we assume it exists or will be downloaded if passed a hub path instead of local
            self.sum_model = None
            self.sum_tokenizer = None

        # Load Translation Model
        try:
            model_name = config.TRANSLATION_MODEL_NAME
            self.trans_tokenizer = MarianTokenizer.from_pretrained(model_name)
            self.trans_model = MarianMTModel.from_pretrained(model_name)
            print("Translation model loaded.")
        except Exception as e:
            print(f"Failed to load translation model: {e}")
            self.trans_model = None
            self.trans_tokenizer = None
            
        self.initialized = True

    def summarize_text(self, text, max_chunk_size=950):
        if not self.sum_model or not self.sum_tokenizer:
            return "Summarization model not available."
            
        try:
            chunks = self._chunk_document_flexible(text, max_chunk_size)
            summaries = [self._generate_single_summary(chunk) for chunk in chunks]
            return ' '.join(summaries)
        except Exception as e:
            print(f"Error during summarization: {e}")
            return "Error generating summary."

    def _generate_single_summary(self, chunk):
        inputs = self.sum_tokenizer.encode("summarize: " + chunk, return_tensors="pt", max_length=512, truncation=True)
        outputs = self.sum_model.generate(
            inputs, 
            max_length=150, 
            min_length=40, 
            length_penalty=2.0, 
            num_beams=4, 
            early_stopping=True
        )
        return self.sum_tokenizer.decode(outputs[0], skip_special_tokens=True)

    def _chunk_document_flexible(self, text, max_chunk_size):
        chunks = []
        current_chunk = []
        current_size = 0

        sentences = re.split(r'(?<!\w\.\w.)(?<![A-Z][a-z]\.)(?<=\.|\?)\s', text)
        for sentence in sentences:
            sentence_size = len(sentence.split())
            if current_size + sentence_size > max_chunk_size and current_chunk:
                chunks.append(' '.join(current_chunk))
                current_chunk = []
                current_size = 0
            current_chunk.append(sentence)
            current_size += sentence_size
        if current_chunk:
            chunks.append(' '.join(current_chunk))

        return chunks

    def translate_text(self, text):
        if not self.trans_model or not self.trans_tokenizer:
            return "Translation model not available."
            
        # Chunking for translation as well since it has limits
        max_length = 512
        chunks = [text[i:i+max_length] for i in range(0, len(text), max_length)]
        
        translated_text = ""
        for chunk in chunks:
            inputs = self.trans_tokenizer(chunk, return_tensors="pt", max_length=512, truncation=True)
            translated = self.trans_model.generate(**inputs)
            translated_chunk = self.trans_tokenizer.decode(translated[0], skip_special_tokens=True)
            translated_text += translated_chunk + " "
            
        return translated_text.strip()

# Global instance
model_manager = ModelManager()
