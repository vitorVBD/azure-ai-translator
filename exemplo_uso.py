#!/usr/bin/env python3
"""
Exemplo de uso do Azure Technical Translator
Demonstra as principais funcionalidades do sistema de tradução

Azure Technical Translator Usage Example
Demonstrates the main features of the translation system
"""

import os
from azure_translator import AzureTechnicalTranslator


def exemplo_basico():
    """Exemplo básico de tradução de texto / Basic text translation example"""
    print("=== EXEMPLO BÁSICO DE TRADUÇÃO ===")
    print("=== BASIC TRANSLATION EXAMPLE ===")
    
    # Inicializar tradutor / Initialize translator
    translator = AzureTechnicalTranslator()
    
    # Texto para traduzir / Text to translate
    texto_original = """
    Machine Learning is a subset of artificial intelligence that focuses on algorithms 
    that can learn from data. It enables computers to make predictions and decisions 
    without being explicitly programmed for every scenario.
    """
    
    print(f"Texto original: {texto_original.strip()}")
    print(f"Original text: {texto_original.strip()}")
    
    # Traduzir para português / Translate to Portuguese
    resultado = translator.translate_text(texto_original, 'pt', 'en')
    
    print(f"\nTradução: {resultado['translated_text']}")
    print(f"Translation: {resultado['translated_text']}")
    print(f"Idioma detectado: {resultado['source_language']}")
    print(f"Detected language: {resultado['source_language']}")
    print(f"Confiança: {resultado['confidence']}")
    print(f"Confidence: {resultado['confidence']}")


def exemplo_artigo_tecnico():
    """Exemplo de tradução de artigo técnico / Technical article translation example"""
    print("\n=== EXEMPLO DE ARTIGO TÉCNICO ===")
    print("=== TECHNICAL ARTICLE EXAMPLE ===")
    
    translator = AzureTechnicalTranslator()
    
    artigo_tecnico = """
    # Introduction to Neural Networks
    
    Neural networks are computing systems inspired by biological neural networks. 
    They consist of interconnected nodes (neurons) that process information using 
    a connectionist approach to computation.
    
    ## Key Components
    
    - **Input Layer**: Receives data from external sources
    - **Hidden Layers**: Process information through weighted connections
    - **Output Layer**: Produces the final result
    
    ## Training Process
    
    The training process involves:
    1. Forward propagation
    2. Loss calculation
    3. Backpropagation
    4. Weight updates
    
    ```python
    import tensorflow as tf
    model = tf.keras.Sequential([
        tf.keras.layers.Dense(128, activation='relu'),
        tf.keras.layers.Dense(10, activation='softmax')
    ])
    ```
    """
    
    print("Artigo técnico original:")
    print("Original technical article:")
    print(artigo_tecnico)
    
    # Traduzir artigo técnico / Translate technical article
    resultado = translator.translate_technical_article(artigo_tecnico, 'pt')
    
    print("\nArtigo traduzido:")
    print("Translated article:")
    print(resultado['translated_text'])
    print(f"\nTipo: {resultado['article_type']}")
    print(f"Type: {resultado['article_type']}")
    print(f"Notas: {resultado['processing_notes']}")
    print(f"Notes: {resultado['processing_notes']}")


def exemplo_deteccao_idioma():
    """Exemplo de detecção automática de idioma / Automatic language detection example"""
    print("\n=== EXEMPLO DE DETECÇÃO DE IDIOMA ===")
    print("=== LANGUAGE DETECTION EXAMPLE ===")
    
    translator = AzureTechnicalTranslator()
    
    textos = [
        "Hello, how are you today?",
        "Hola, ¿cómo estás hoy?",
        "Bonjour, comment allez-vous aujourd'hui?",
        "Olá, como você está hoje?",
        "Hallo, wie geht es dir heute?"
    ]
    
    for texto in textos:
        idioma_detectado = translator.detect_language(texto)
        print(f"'{texto}' → {idioma_detectado}")


def exemplo_estatisticas():
    """Exemplo de análise de estatísticas do texto / Text statistics analysis example"""
    print("\n=== EXEMPLO DE ESTATÍSTICAS ===")
    print("=== STATISTICS EXAMPLE ===")
    
    translator = AzureTechnicalTranslator()
    
    texto_longo = """
    Artificial Intelligence (AI) has revolutionized numerous industries and continues 
    to shape the future of technology. From healthcare to finance, from transportation 
    to entertainment, AI applications are becoming increasingly sophisticated and 
    integrated into our daily lives.
    
    Machine Learning, a subset of AI, enables systems to automatically learn and 
    improve from experience without being explicitly programmed. Deep Learning, 
    which is a subset of Machine Learning, uses neural networks with multiple layers 
    to model and understand complex patterns in data.
    
    The potential of AI is vast, but it also brings challenges such as ethical 
    considerations, job displacement, and the need for proper regulation. As we 
    continue to advance in this field, it is crucial to balance innovation with 
    responsibility.
    """
    
    stats = translator.get_translation_stats(texto_longo)
    
    print("Estatísticas do texto:")
    print("Text statistics:")
    for chave, valor in stats.items():
        print(f"  {chave}: {valor}")


def exemplo_idiomas_suportados():
    """Exemplo de listagem de idiomas suportados / Supported languages listing example"""
    print("\n=== IDIOMAS SUPORTADOS ===")
    print("=== SUPPORTED LANGUAGES ===")
    
    translator = AzureTechnicalTranslator()
    idiomas = translator.get_supported_languages()
    
    print("Idiomas disponíveis para tradução:")
    print("Available languages for translation:")
    for codigo, nome in idiomas.items():
        print(f"  {codigo}: {nome}")


def exemplo_traducao_arquivo():
    """Exemplo de tradução de arquivo / File translation example"""
    print("\n=== EXEMPLO DE TRADUÇÃO DE ARQUIVO ===")
    print("=== FILE TRANSLATION EXAMPLE ===")
    
    # Criar arquivo de exemplo / Create example file
    arquivo_exemplo = "exemplo_artigo.txt"
    conteudo = """
    # Cloud Computing Fundamentals
    
    Cloud computing is the delivery of computing services including servers, storage, 
    databases, networking, software, analytics, and intelligence over the Internet 
    ("the cloud") to offer faster innovation, flexible resources, and economies of scale.
    
    ## Service Models
    
    - **Infrastructure as a Service (IaaS)**: Virtual machines, storage, networks
    - **Platform as a Service (PaaS)**: Development environments and tools
    - **Software as a Service (SaaS)**: Applications delivered over the internet
    
    ## Benefits
    
    1. Cost reduction
    2. Scalability
    3. Flexibility
    4. Security
    5. Automatic updates
    """
    
    # Salvar arquivo / Save file
    with open(arquivo_exemplo, 'w', encoding='utf-8') as f:
        f.write(conteudo)
    
    print(f"Arquivo criado: {arquivo_exemplo}")
    print(f"File created: {arquivo_exemplo}")
    
    # Traduzir arquivo / Translate file
    translator = AzureTechnicalTranslator()
    resultado = translator.translate_file(arquivo_exemplo, 'pt', 'en')
    
    print(f"Arquivo traduzido salvo em: {resultado['output_file']}")
    print(f"Translated file saved as: {resultado['output_file']}")
    
    # Mostrar conteúdo traduzido / Show translated content
    with open(resultado['output_file'], 'r', encoding='utf-8') as f:
        print("\nConteúdo traduzido:")
        print("Translated content:")
        print(f.read())
    
    # Limpar arquivos / Clean up files
    os.remove(arquivo_exemplo)
    os.remove(resultado['output_file'])
    print(f"\nArquivos temporários removidos.")
    print("Temporary files removed.")


def main():
    """Executa todos os exemplos / Executes all examples"""
    print("EXEMPLOS DE USO DO AZURE TECHNICAL TRANSLATOR")
    print("AZURE TECHNICAL TRANSLATOR USAGE EXAMPLES")
    print("=" * 60)
    
    try:
        exemplo_basico()
        exemplo_artigo_tecnico()
        exemplo_deteccao_idioma()
        exemplo_estatisticas()
        exemplo_idiomas_suportados()
        exemplo_traducao_arquivo()
        
        print("\n" + "=" * 60)
        print("Todos os exemplos executados com sucesso!")
        print("All examples executed successfully!")
        
    except Exception as e:
        print(f"\nErro durante execução dos exemplos: {e}")
        print(f"Error during example execution: {e}")
        print("Verifique se as configurações do Azure estão corretas.")
        print("Check if Azure configurations are correct.")


if __name__ == "__main__":
    main()
