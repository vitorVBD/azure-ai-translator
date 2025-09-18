#!/usr/bin/env python3
"""
Interface de Linha de Comando para Tradução de Artigos Técnicos
Usando Azure AI Translator

Uso:
    python main.py --text "Texto para traduzir" --target pt
    python main.py --file artigo.txt --target en --source pt
    python main.py --interactive
"""

import argparse
import sys
import json
from pathlib import Path
from typing import Optional

from azure_translator import AzureTechnicalTranslator


def create_parser() -> argparse.ArgumentParser:
    """Cria o parser de argumentos da linha de comando"""
    parser = argparse.ArgumentParser(
        description="Traduzir artigos técnicos usando Azure AI Translator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos de uso:
  %(prog)s --text "Hello world" --target pt
  %(prog)s --file documento.txt --target en --source pt
  %(prog)s --interactive
  %(prog)s --languages
  %(prog)s --stats --text "Texto para analisar"
        """
    )
    
    # Grupo de entrada (mutuamente exclusivo)
    input_group = parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument(
        '--text', '-t',
        type=str,
        help='Texto para traduzir'
    )
    input_group.add_argument(
        '--file', '-f',
        type=str,
        help='Caminho do arquivo para traduzir'
    )
    input_group.add_argument(
        '--interactive', '-i',
        action='store_true',
        help='Modo interativo'
    )
    input_group.add_argument(
        '--languages', '-l',
        action='store_true',
        help='Listar idiomas suportados'
    )
    input_group.add_argument(
        '--stats', '-s',
        action='store_true',
        help='Mostrar estatísticas do texto'
    )
    
    # Parâmetros de tradução
    parser.add_argument(
        '--target', '-tg',
        type=str,
        default='pt',
        help='Idioma de destino (padrão: pt)'
    )
    parser.add_argument(
        '--source', '-src',
        type=str,
        default='auto',
        help='Idioma de origem (padrão: auto)'
    )
    parser.add_argument(
        '--output', '-o',
        type=str,
        help='Arquivo de saída (apenas para --file)'
    )
    
    # Opções de configuração
    parser.add_argument(
        '--endpoint',
        type=str,
        help='Endpoint do Azure Translator'
    )
    parser.add_argument(
        '--key',
        type=str,
        help='Chave do Azure Translator'
    )
    parser.add_argument(
        '--region',
        type=str,
        help='Região do Azure Translator'
    )
    
    # Opções de saída
    parser.add_argument(
        '--format', '-fmt',
        choices=['text', 'json', 'detailed'],
        default='text',
        help='Formato de saída (padrão: text)'
    )
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Saída verbosa'
    )
    parser.add_argument(
        '--quiet', '-q',
        action='store_true',
        help='Saída silenciosa (apenas erros)'
    )
    
    return parser


def print_supported_languages(translator: AzureTechnicalTranslator):
    """Imprime lista de idiomas suportados"""
    languages = translator.get_supported_languages()
    print("\nIdiomas suportados:")
    print("-" * 40)
    for code, name in languages.items():
        print(f"{code:3} - {name}")
    print()


def print_translation_stats(translator: AzureTechnicalTranslator, text: str):
    """Imprime estatísticas do texto"""
    stats = translator.get_translation_stats(text)
    print("\nEstatísticas do texto:")
    print("-" * 30)
    print(f"Caracteres: {stats['character_count']:,}")
    print(f"Palavras: {stats['word_count']:,}")
    print(f"Sentenças: {stats['sentence_count']:,}")
    print(f"Parágrafos: {stats['paragraph_count']:,}")
    print()


def format_output(result: dict, format_type: str, verbose: bool = False):
    """Formata a saída conforme solicitado"""
    if format_type == 'json':
        print(json.dumps(result, indent=2, ensure_ascii=False))
    elif format_type == 'detailed':
        print("\n" + "="*60)
        print("RESULTADO DA TRADUÇÃO")
        print("="*60)
        print(f"Idioma de origem: {result.get('source_language', 'N/A')}")
        print(f"Idioma de destino: {result.get('target_language', 'N/A')}")
        print(f"Confiança: {result.get('confidence', 'N/A')}")
        if 'output_file' in result:
            print(f"Arquivo de saída: {result['output_file']}")
        print("\nTexto original:")
        print("-" * 30)
        print(result.get('original_text', '')[:200] + "..." if len(result.get('original_text', '')) > 200 else result.get('original_text', ''))
        print("\nTexto traduzido:")
        print("-" * 30)
        print(result.get('translated_text', ''))
        if verbose and 'processing_notes' in result:
            print(f"\nNotas: {result['processing_notes']}")
    else:  # text format
        print(result.get('translated_text', ''))


def interactive_mode(translator: AzureTechnicalTranslator):
    """Modo interativo para tradução"""
    print("\n" + "="*60)
    print("MODO INTERATIVO - TRADUÇÃO DE ARTIGOS TÉCNICOS")
    print("="*60)
    print("Digite 'help' para ver comandos disponíveis")
    print("Digite 'quit' ou 'exit' para sair")
    print()
    
    while True:
        try:
            command = input("> ").strip().lower()
            
            if command in ['quit', 'exit', 'q']:
                print("Até logo!")
                break
            elif command == 'help':
                print_help()
            elif command == 'languages':
                print_supported_languages(translator)
            elif command == 'stats':
                text = input("Digite o texto para análise: ").strip()
                if text:
                    print_translation_stats(translator, text)
            elif command.startswith('translate'):
                parts = command.split(' ', 1)
                if len(parts) > 1:
                    text = parts[1]
                    target = input("Idioma de destino (pt/en/es/fr/de/it/ja/ko/zh/ru/ar): ").strip() or 'pt'
                    result = translator.translate_text(text, target)
                    print(f"\nTradução ({result['source_language']} → {result['target_language']}):")
                    print("-" * 50)
                    print(result['translated_text'])
                    print()
            else:
                print("Comando não reconhecido. Digite 'help' para ver os comandos disponíveis.")
                
        except KeyboardInterrupt:
            print("\nAté logo!")
            break
        except Exception as e:
            print(f"Erro: {e}")


def print_help():
    """Imprime ajuda do modo interativo"""
    print("\nComandos disponíveis:")
    print("  translate <texto>  - Traduzir texto")
    print("  languages         - Listar idiomas suportados")
    print("  stats             - Analisar estatísticas do texto")
    print("  help              - Mostrar esta ajuda")
    print("  quit/exit         - Sair do programa")
    print()


def main():
    """Função principal"""
    parser = create_parser()
    args = parser.parse_args()
    
    try:
        # Configurar logging baseado na verbosidade
        if args.quiet:
            import logging
            logging.getLogger().setLevel(logging.ERROR)
        elif args.verbose:
            import logging
            logging.getLogger().setLevel(logging.DEBUG)
        
        # Inicializar tradutor
        translator = AzureTechnicalTranslator(
            endpoint=args.endpoint,
            key=args.key,
            region=args.region
        )
        
        # Processar comando
        if args.languages:
            print_supported_languages(translator)
            return
        
        if args.interactive:
            interactive_mode(translator)
            return
        
        if args.stats:
            if not args.text:
                print("Erro: --stats requer --text")
                sys.exit(1)
            print_translation_stats(translator, args.text)
            return
        
        # Tradução
        if args.text:
            result = translator.translate_text(args.text, args.target, args.source)
            format_output(result, args.format, args.verbose)
            
        elif args.file:
            if not Path(args.file).exists():
                print(f"Erro: Arquivo não encontrado: {args.file}")
                sys.exit(1)
            
            result = translator.translate_file(
                args.file, 
                args.target, 
                args.source, 
                args.output
            )
            format_output(result, args.format, args.verbose)
            
    except KeyboardInterrupt:
        print("\nOperação cancelada pelo usuário.")
        sys.exit(1)
    except Exception as e:
        print(f"Erro: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
