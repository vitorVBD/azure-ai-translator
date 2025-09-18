"""
Algoritmo de Tradução de Artigos Técnicos usando Azure AI
Autor: Assistente IA
Data: 2024
"""

import os
import logging
from typing import List, Dict, Optional, Tuple
from pathlib import Path
from dotenv import load_dotenv
from azure.ai.translation.text import TextTranslationClient, TranslatorCredential
from azure.ai.translation.text.models import InputTextItem
from azure.core.exceptions import AzureError

# Carregar variáveis de ambiente
load_dotenv()

class AzureTechnicalTranslator:
    """
    Classe para tradução de artigos técnicos usando Azure AI Translator
    """
    
    def __init__(self, endpoint: Optional[str] = None, key: Optional[str] = None, region: Optional[str] = None):
        """
        Inicializa o cliente de tradução do Azure
        
        Args:
            endpoint: URL do endpoint do Azure Translator
            key: Chave de API do Azure Translator
            region: Região do Azure Translator
        """
        self.endpoint = endpoint or os.getenv('AZURE_TRANSLATOR_ENDPOINT')
        self.key = key or os.getenv('AZURE_TRANSLATOR_KEY')
        self.region = region or os.getenv('AZURE_TRANSLATOR_REGION')
        
        # Configurar logging
        self._setup_logging()
        
        # Validar configurações
        if not all([self.endpoint, self.key, self.region]):
            raise ValueError(
                "Configurações do Azure Translator não encontradas. "
                "Verifique as variáveis de ambiente ou passe os parâmetros diretamente."
            )
        
        # Inicializar cliente
        self._initialize_client()
        
        # Idiomas suportados para artigos técnicos
        self.supported_languages = {
            'pt': 'Portuguese',
            'en': 'English', 
            'es': 'Spanish',
            'fr': 'French',
            'de': 'German',
            'it': 'Italian',
            'ja': 'Japanese',
            'ko': 'Korean',
            'zh': 'Chinese (Simplified)',
            'ru': 'Russian',
            'ar': 'Arabic'
        }
    
    def _setup_logging(self):
        """Configura o sistema de logging"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('translation.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def _initialize_client(self):
        """Inicializa o cliente do Azure Translator"""
        try:
            credential = TranslatorCredential(self.key, self.region)
            self.client = TextTranslationClient(endpoint=self.endpoint, credential=credential)
            self.logger.info("Cliente Azure Translator inicializado com sucesso")
        except Exception as e:
            self.logger.error(f"Erro ao inicializar cliente Azure Translator: {e}")
            raise
    
    def detect_language(self, text: str) -> str:
        """
        Detecta o idioma do texto
        
        Args:
            text: Texto para detectar o idioma
            
        Returns:
            Código do idioma detectado
        """
        try:
            if len(text.strip()) < 3:
                return 'auto'
            
            response = self.client.detect_language(
                body=[InputTextItem(text=text[:1000])]  # Limitar para detecção
            )
            
            if response and len(response) > 0:
                detected_language = response[0].language
                confidence = response[0].score
                self.logger.info(f"Idioma detectado: {detected_language} (confiança: {confidence:.2f})")
                return detected_language
            else:
                self.logger.warning("Não foi possível detectar o idioma")
                return 'auto'
                
        except AzureError as e:
            self.logger.error(f"Erro na detecção de idioma: {e}")
            return 'auto'
        except Exception as e:
            self.logger.error(f"Erro inesperado na detecção de idioma: {e}")
            return 'auto'
    
    def translate_text(self, text: str, target_language: str, source_language: str = 'auto') -> Dict[str, str]:
        """
        Traduz um texto
        
        Args:
            text: Texto para traduzir
            target_language: Idioma de destino
            source_language: Idioma de origem (padrão: auto)
            
        Returns:
            Dicionário com informações da tradução
        """
        try:
            # Detectar idioma se necessário
            if source_language == 'auto':
                source_language = self.detect_language(text)
            
            # Validar idiomas
            if target_language not in self.supported_languages:
                raise ValueError(f"Idioma de destino não suportado: {target_language}")
            
            # Dividir texto em chunks se muito longo
            max_chunk_size = 5000  # Limite do Azure
            chunks = self._split_text_into_chunks(text, max_chunk_size)
            
            translated_chunks = []
            detected_source_lang = source_language
            
            for i, chunk in enumerate(chunks):
                self.logger.info(f"Traduzindo chunk {i+1}/{len(chunks)}")
                
                response = self.client.translate(
                    content=[InputTextItem(text=chunk)],
                    to=[target_language],
                    from_parameter=detected_source_lang
                )
                
                if response and len(response) > 0:
                    translation = response[0].translations[0].text
                    translated_chunks.append(translation)
                    
                    # Atualizar idioma detectado se ainda for 'auto'
                    if detected_source_lang == 'auto' and response[0].detected_language:
                        detected_source_lang = response[0].detected_language.language
                else:
                    self.logger.error(f"Falha na tradução do chunk {i+1}")
                    translated_chunks.append(chunk)  # Manter texto original em caso de erro
            
            # Combinar chunks traduzidos
            full_translation = ' '.join(translated_chunks)
            
            return {
                'original_text': text,
                'translated_text': full_translation,
                'source_language': detected_source_lang,
                'target_language': target_language,
                'confidence': 0.95  # Valor estimado
            }
            
        except AzureError as e:
            self.logger.error(f"Erro do Azure na tradução: {e}")
            raise
        except Exception as e:
            self.logger.error(f"Erro inesperado na tradução: {e}")
            raise
    
    def translate_file(self, file_path: str, target_language: str, source_language: str = 'auto', 
                      output_path: Optional[str] = None) -> Dict[str, str]:
        """
        Traduz um arquivo de texto
        
        Args:
            file_path: Caminho do arquivo para traduzir
            target_language: Idioma de destino
            source_language: Idioma de origem
            output_path: Caminho do arquivo de saída (opcional)
            
        Returns:
            Dicionário com informações da tradução
        """
        try:
            # Ler arquivo
            file_path = Path(file_path)
            if not file_path.exists():
                raise FileNotFoundError(f"Arquivo não encontrado: {file_path}")
            
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            self.logger.info(f"Iniciando tradução do arquivo: {file_path}")
            
            # Traduzir conteúdo
            result = self.translate_text(content, target_language, source_language)
            
            # Salvar arquivo traduzido
            if output_path is None:
                output_path = file_path.parent / f"{file_path.stem}_translated_{target_language}{file_path.suffix}"
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(result['translated_text'])
            
            self.logger.info(f"Arquivo traduzido salvo em: {output_path}")
            
            result['output_file'] = str(output_path)
            return result
            
        except Exception as e:
            self.logger.error(f"Erro na tradução do arquivo: {e}")
            raise
    
    def translate_technical_article(self, text: str, target_language: str, 
                                  source_language: str = 'auto') -> Dict[str, str]:
        """
        Traduz um artigo técnico com otimizações específicas
        
        Args:
            text: Texto do artigo técnico
            target_language: Idioma de destino
            source_language: Idioma de origem
            
        Returns:
            Dicionário com informações da tradução
        """
        try:
            # Pré-processar texto técnico
            processed_text = self._preprocess_technical_text(text)
            
            # Traduzir
            result = self.translate_text(processed_text, target_language, source_language)
            
            # Pós-processar tradução
            result['translated_text'] = self._postprocess_technical_text(
                result['translated_text'], target_language
            )
            
            # Adicionar metadados específicos para artigos técnicos
            result['article_type'] = 'technical'
            result['processing_notes'] = 'Otimizado para terminologia técnica'
            
            return result
            
        except Exception as e:
            self.logger.error(f"Erro na tradução do artigo técnico: {e}")
            raise
    
    def _split_text_into_chunks(self, text: str, max_size: int) -> List[str]:
        """
        Divide o texto em chunks menores para processamento
        
        Args:
            text: Texto para dividir
            max_size: Tamanho máximo de cada chunk
            
        Returns:
            Lista de chunks
        """
        if len(text) <= max_size:
            return [text]
        
        chunks = []
        sentences = text.split('. ')
        current_chunk = ""
        
        for sentence in sentences:
            if len(current_chunk + sentence) <= max_size:
                current_chunk += sentence + ". "
            else:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = sentence + ". "
        
        if current_chunk:
            chunks.append(current_chunk.strip())
        
        return chunks
    
    def _preprocess_technical_text(self, text: str) -> str:
        """
        Pré-processa texto técnico para melhor tradução
        
        Args:
            text: Texto original
            
        Returns:
            Texto pré-processado
        """
        # Preservar quebras de linha importantes
        text = text.replace('\n\n', ' [PARAGRAPH_BREAK] ')
        text = text.replace('\n', ' [LINE_BREAK] ')
        
        # Preservar código e comandos
        import re
        code_pattern = r'`([^`]+)`'
        text = re.sub(code_pattern, r'[CODE_START]\1[CODE_END]', text)
        
        return text
    
    def _postprocess_technical_text(self, text: str, target_language: str) -> str:
        """
        Pós-processa texto traduzido para restaurar formatação
        
        Args:
            text: Texto traduzido
            target_language: Idioma de destino
            
        Returns:
            Texto pós-processado
        """
        # Restaurar quebras de linha
        text = text.replace('[PARAGRAPH_BREAK]', '\n\n')
        text = text.replace('[LINE_BREAK]', '\n')
        
        # Restaurar código
        text = text.replace('[CODE_START]', '`')
        text = text.replace('[CODE_END]', '`')
        
        return text
    
    def get_supported_languages(self) -> Dict[str, str]:
        """
        Retorna lista de idiomas suportados
        
        Returns:
            Dicionário com códigos e nomes dos idiomas
        """
        return self.supported_languages.copy()
    
    def get_translation_stats(self, text: str) -> Dict[str, int]:
        """
        Retorna estatísticas do texto para tradução
        
        Args:
            text: Texto para analisar
            
        Returns:
            Dicionário com estatísticas
        """
        return {
            'character_count': len(text),
            'word_count': len(text.split()),
            'sentence_count': len([s for s in text.split('.') if s.strip()]),
            'paragraph_count': len([p for p in text.split('\n\n') if p.strip()])
        }
