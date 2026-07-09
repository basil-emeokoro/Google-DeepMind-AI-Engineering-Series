# Research Notes: Language Modeling Foundations

## Table of Contents

- [TinyStories](#tinystories)
- [GPT](#gpt)
- [Transformer](#transformer)
- [Scaling Laws](#scaling-laws)
- [Language Modeling](#language-modeling)
- [Next Token Prediction](#next-token-prediction)
- [Citations](#citations)

## TinyStories

TinyStories showed that small language models can learn coherent language patterns from carefully designed synthetic stories. It is relevant because it makes language modeling easier to study at small scale.

## GPT

GPT-style models use autoregressive next-token prediction. They generate text one token at a time, conditioning each prediction on the previous context.

## Transformer

The Transformer architecture uses self-attention to model relationships between tokens. This architecture made modern large-scale language modeling practical and remains foundational for GPT-style systems.

## Scaling Laws

Scaling laws study how model performance changes with more parameters, data, and compute. They help explain why larger models often improve predictably, while also highlighting trade-offs in cost and efficiency.

## Language Modeling

Language modeling estimates the probability of token sequences. In an autoregressive setting, a model estimates each next token conditioned on earlier tokens.

## Next Token Prediction

Next-token prediction is the core training and inference objective behind many generative language models. The lab's probability distribution over candidate words is a small, human-readable version of this concept.

## Citations

- Eldan, R., & Li, Y. (2023). TinyStories: How small can language models be and still speak coherent English?
- Radford, A., Narasimhan, K., Salimans, T., & Sutskever, I. (2018). Improving language understanding by generative pre-training.
- Radford, A., Wu, J., Child, R., Luan, D., Amodei, D., & Sutskever, I. (2019). Language models are unsupervised multitask learners.
- Brown, T. B., et al. (2020). Language models are few-shot learners.
- Vaswani, A., et al. (2017). Attention is all you need.
- Kaplan, J., et al. (2020). Scaling laws for neural language models.

