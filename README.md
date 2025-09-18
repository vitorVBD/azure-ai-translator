# Azure Technical Translator

Um algoritmo em Python para traduzir artigos técnicos usando Azure AI Translator, com funcionalidades avançadas para processamento de texto técnico e múltiplas interfaces de uso.

A Python algorithm for translating technical articles using Azure AI Translator, with advanced features for technical text processing and multiple usage interfaces.

## 🚀 Características / Features

- **Tradução de Texto**: Tradução simples de texto com detecção automática de idioma
- **Text Translation**: Simple text translation with automatic language detection
- **Artigos Técnicos**: Otimizado para tradução de conteúdo técnico com preservação de formatação
- **Technical Articles**: Optimized for technical content translation with formatting preservation
- **Processamento de Arquivos**: Tradução de arquivos de texto completos
- **File Processing**: Complete text file translation
- **Detecção de Idioma**: Identificação automática do idioma de origem
- **Language Detection**: Automatic source language identification
- **Múltiplos Idiomas**: Suporte a 11 idiomas principais
- **Multiple Languages**: Support for 11 major languages
- **Interface CLI**: Linha de comando completa com modo interativo
- **CLI Interface**: Complete command line with interactive mode
- **Logging**: Sistema de logs para monitoramento e debug
- **Logging**: Log system for monitoring and debugging
- **Estatísticas**: Análise de estatísticas do texto (caracteres, palavras, etc.)
- **Statistics**: Text statistics analysis (characters, words, etc.)

## 📋 Pré-requisitos / Prerequisites

1. **Conta Azure**: Necessário ter uma conta Azure ativa
   **Azure Account**: Need to have an active Azure account
2. **Azure Translator Resource**: Criar um recurso de Translator no Azure
   **Azure Translator Resource**: Create a Translator resource in Azure
3. **Python 3.7+**: Versão do Python compatível
   **Python 3.7+**: Compatible Python version
4. **Chaves de API**: Obter chave e endpoint do Azure Translator
   **API Keys**: Get key and endpoint from Azure Translator

## 🛠️ Instalação / Installation

1. **Clone ou baixe o projeto** / **Clone or download the project**:
   ```bash
   git clone <repository-url>
   cd traducao_azure_ai
   ```

2. **Instale as dependências** / **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure as variáveis de ambiente** / **Configure environment variables**:
   ```bash
   cp config_example.env .env
   ```
   
   Edite o arquivo `.env` com suas credenciais / Edit the `.env` file with your credentials:
   ```env
   AZURE_TRANSLATOR_KEY=sua_chave_aqui
   AZURE_TRANSLATOR_ENDPOINT=https://seu-recurso.cognitiveservices.azure.com/
   AZURE_TRANSLATOR_REGION=sua_regiao_aqui
   ```

## 🎯 Uso / Usage

### Interface de Linha de Comando / Command Line Interface

#### Tradução de Texto / Text Translation
```bash
python main.py --text "Hello world" --target pt
```

#### Tradução de Arquivo / File Translation
```bash
python main.py --file documento.txt --target en --source pt
```

#### Modo Interativo / Interactive Mode
```bash
python main.py --interactive
```

#### Listar Idiomas Suportados / List Supported Languages
```bash
python main.py --languages
```

#### Análise de Estatísticas / Statistics Analysis
```bash
python main.py --stats --text "Texto para analisar"
```

### Uso Programático / Programmatic Usage

```python
from azure_translator import AzureTechnicalTranslator

# Inicializar tradutor / Initialize translator
translator = AzureTechnicalTranslator()

# Traduzir texto simples / Translate simple text
resultado = translator.translate_text(
    "Machine Learning is fascinating", 
    target_language='pt'
)

# Traduzir artigo técnico / Translate technical article
artigo = """
# Neural Networks
Neural networks are computing systems...
"""
resultado = translator.translate_technical_article(artigo, 'pt')

# Traduzir arquivo / Translate file
resultado = translator.translate_file('documento.txt', 'en', 'pt')
```

## 🌍 Idiomas Suportados / Supported Languages

| Código / Code | Idioma / Language |
|--------|--------|
| pt | Portuguese |
| en | English |
| es | Spanish |
| fr | French |
| de | German |
| it | Italian |
| ja | Japanese |
| ko | Korean |
| zh | Chinese (Simplified) |
| ru | Russian |
| ar | Arabic |

## 📊 Funcionalidades Avançadas / Advanced Features

### Detecção Automática de Idioma / Automatic Language Detection
```python
idioma = translator.detect_language("Bonjour le monde")
print(idioma)  # 'fr'
```

### Estatísticas do Texto / Text Statistics
```python
stats = translator.get_translation_stats(texto)
print(f"Caracteres: {stats['character_count']}")
print(f"Palavras: {stats['word_count']}")
```

### Processamento de Artigos Técnicos / Technical Article Processing
- Preserva formatação Markdown / Preserves Markdown formatting
- Mantém blocos de código / Maintains code blocks
- Otimiza terminologia técnica / Optimizes technical terminology
- Preserva quebras de linha e parágrafos / Preserves line breaks and paragraphs

## 🔧 Configuração Avançada / Advanced Configuration

### Parâmetros Personalizados / Custom Parameters
```python
translator = AzureTechnicalTranslator(
    endpoint="https://seu-endpoint.cognitiveservices.azure.com/",
    key="sua_chave",
    region="sua_regiao"
)
```

### Logging
O sistema gera logs em `translation.log` e no console. Configure o nível de log:
The system generates logs in `translation.log` and console. Configure log level:
```bash
python main.py --verbose  # Log detalhado / Detailed log
python main.py --quiet    # Apenas erros / Errors only
```

## 📝 Exemplos / Examples

Execute o arquivo de exemplos para ver todas as funcionalidades:
Run the examples file to see all features:
```bash
python exemplo_uso.py
```

### Exemplo de Artigo Técnico / Technical Article Example
```python
artigo = """
# Introduction to Machine Learning

Machine Learning (ML) is a subset of artificial intelligence that focuses on 
algorithms that can learn from data.

## Key Concepts

- **Supervised Learning**: Learning with labeled data
- **Unsupervised Learning**: Finding patterns in unlabeled data
- **Reinforcement Learning**: Learning through interaction

```python
from sklearn import datasets
iris = datasets.load_iris()
```
"""

resultado = translator.translate_technical_article(artigo, 'pt')
```

## 🚨 Tratamento de Erros / Error Handling

O sistema inclui tratamento robusto de erros:
The system includes robust error handling:
- Validação de configurações / Configuration validation
- Tratamento de limites de API / API limits handling
- Recuperação de falhas de rede / Network failure recovery
- Logs detalhados para debug / Detailed logs for debugging

## 📈 Limitações e Considerações / Limitations and Considerations

- **Limite de caracteres**: 50.000 caracteres por requisição
  **Character limit**: 50,000 characters per request
- **Rate limiting**: Respeita limites da API do Azure
  **Rate limiting**: Respects Azure API limits
- **Custos**: Cada tradução consome créditos do Azure
  **Costs**: Each translation consumes Azure credits
- **Idiomas**: Limitado aos idiomas suportados pelo Azure Translator
  **Languages**: Limited to languages supported by Azure Translator

## 🔒 Segurança / Security

- Nunca commite suas chaves de API
  Never commit your API keys
- Use variáveis de ambiente para credenciais
  Use environment variables for credentials
- Mantenha suas chaves seguras e rotacione regularmente
  Keep your keys secure and rotate them regularly

## 🤝 Contribuição / Contributing

1. Fork o projeto / Fork the project
2. Crie uma branch para sua feature / Create a branch for your feature
3. Commit suas mudanças / Commit your changes
4. Push para a branch / Push to the branch
5. Abra um Pull Request / Open a Pull Request

## 📄 Licença / License

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para detalhes.
This project is under the MIT license. See the LICENSE file for details.

## 🆘 Suporte / Support

Para suporte e dúvidas:
For support and questions:
1. Verifique a documentação do Azure Translator
   Check the Azure Translator documentation
2. Consulte os logs em `translation.log`
   Check the logs in `translation.log`
3. Execute com `--verbose` para debug detalhado
   Run with `--verbose` for detailed debug
4. Abra uma issue no repositório
   Open an issue in the repository

## 🔄 Changelog

### v1.0.0
- Implementação inicial / Initial implementation
- Tradução de texto e arquivos / Text and file translation
- Interface CLI completa / Complete CLI interface
- Modo interativo / Interactive mode
- Detecção de idioma / Language detection
- Processamento de artigos técnicos / Technical article processing
- Sistema de logging / Logging system
- Exemplos e documentação / Examples and documentation
