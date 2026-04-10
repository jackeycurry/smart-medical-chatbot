from abc import ABC, abstractmethod
from typing import Optional
from langchain_core.embeddings import Embeddings
from langchain_community.chat_models.tongyi import BaseChatModel
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_community.chat_models.tongyi import ChatTongyi
from utils.config_handler import rag_conf

class BaseModelFactory(ABC):
    @abstractmethod
    def generator(self) -> Optional[Embeddings | BaseChatModel]:
        pass


class ChatModelFactory(BaseModelFactory):
    def generator(self) -> Optional[Embeddings | BaseChatModel]:
        try:
            return ChatTongyi(model=rag_conf["chat_model_name"])
        except Exception as e:
            print(f"Error initializing ChatTongyi: {e}")
            import traceback
            traceback.print_exc()
            return None


class EmbeddingsFactory(BaseModelFactory):
    def generator(self) -> Optional[Embeddings | BaseChatModel]:
        try:
            return DashScopeEmbeddings(model=rag_conf["embedding_model_name"])
        except Exception as e:
            print(f"Error initializing DashScopeEmbeddings: {e}")
            import traceback
            traceback.print_exc()
            return None


chat_model = ChatModelFactory().generator()
embedding_model = EmbeddingsFactory().generator()