#!/usr/bin/env python3
import sentencepiece as spm
import torch
from nmt_model import NMT

def translate(model_path, src_sentence, src_model_path='src.model'):
    """翻译单个句子"""
    # 1. 加载分词器
    sp = spm.SentencePieceProcessor()
    sp.load(src_model_path)
    
    # 2. 加载模型
    model = NMT.load(model_path)
    model.eval()
    
    # 3. 分词
    src_tokens = sp.encode_as_pieces(src_sentence)
    
    # 4. Beam search 解码
    hypotheses = model.beam_search(src_tokens, beam_size=5, max_decoding_time_step=70)
    
    # 5. 获取最佳翻译并合并子词
    best_hyp = hypotheses[0]
    translation = ''.join(best_hyp.value).replace('▁', ' ')
    
    return translation.strip()

if __name__ == '__main__':
    # 使用示例
    model_path = 'model.bin'
    while True:
        sentence = input()
        print(translate(model_path, sentence))