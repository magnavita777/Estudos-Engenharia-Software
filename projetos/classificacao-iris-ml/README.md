# Classificação de Flores Iris com Machine Learning

Projeto acadêmico de Engenharia de Software. Rede neural simples em TensorFlow que classifica as três espécies da flor Iris (setosa, versicolor e virginica) a partir de quatro medidas: comprimento e largura da sépala e da pétala.

## Como funciona

1. Os dados vêm do dataset Iris do scikit-learn, com 150 amostras.
2. O conjunto é separado em treino e teste (80/20), mantendo a proporção das espécies nos dois lados com `stratify`.
3. As medidas passam por padronização com `StandardScaler`, porque a rede aprende melhor quando as variáveis estão numa escala parecida.
4. A rede tem duas camadas escondidas com 10 neurônios e ativação ReLU, e uma saída com 3 neurônios e softmax, uma probabilidade para cada espécie.
5. O treino roda por 100 épocas, com 10% do treino reservado para validação. No fim, o modelo é avaliado nos dados de teste e as previsões são comparadas com as espécies reais.

## Resultado

Acurácia em torno de 93% no conjunto de teste. Os erros ficam concentrados entre versicolor e virginica, as duas espécies com medidas mais parecidas. A setosa é bem mais fácil de separar, porque as pétalas dela são bem menores.

## Como rodar

```bash
pip install tensorflow scikit-learn numpy
python classificacao_iris.py
```

## O que pratiquei

- Pipeline de machine learning: carga, separação, padronização, treino e avaliação
- Rede neural com TensorFlow/Keras
- Função de perda `sparse_categorical_crossentropy` para rótulos inteiros
- Leitura de resultado com acurácia e comparação real x previsto
