from abc import ABC, abstractmethod
from typing import Optional

class IStorageClient(ABC):
    @abstractmethod
    async def upload_file(self, bucket: str, path: str, file_content: bytes) -> str:
        """Uploads a file and returns the public URL."""
        pass

    @abstractmethod
    async def download_file(self, bucket: str, path: str) -> bytes:
        """Downloads a file by path."""
        pass

    @abstractmethod
    async def delete_file(self, bucket: str, path: str) -> bool:
        """Deletes a file."""
        pass

class SupabaseStorageClient(IStorageClient):
    def __init__(self, url: str, key: str):
        self.url = url
        self.key = key
        # In real impl: from supabase import create_client
        # self.client = create_client(url, key)

    async def upload_file(self, bucket: str, path: str, file_content: bytes) -> str:
        # Mock implementation
        return f"https://{self.url}/storage/v1/object/public/{bucket}/{path}"

    async def download_file(self, bucket: str, path: str) -> bytes:
        # Mock implementation
        return b"fake document content"

    async def delete_file(self, bucket: str, path: str) -> bool:
        # Mock implementation
        return True
