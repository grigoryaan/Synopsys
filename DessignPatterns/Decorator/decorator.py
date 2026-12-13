from abc import ABC, abstractmethod


class DataSource(ABC):
    @abstractmethod
    def write_data(self, data: str) -> None:
        pass


class FileDataSource(DataSource):
    def write_data(self, data: str) -> None:
        print(f"Writing to file: {data}")


class DataSourceDecorator(DataSource):
    def __init__(self, wrapped: DataSource):
        self._wrapped = wrapped

    def write_data(self, data: str) -> None:
        self._wrapped.write_data(data)


class EncryptionDecorator(DataSourceDecorator):
    def write_data(self, data: str) -> None:
        encrypted = f"ENC({data})"
        super().write_data(encrypted)


class CompressionDecorator(DataSourceDecorator):
    def write_data(self, data: str) -> None:
        compressed = f"ZIP({data})"
        super().write_data(compressed)


if __name__ == "__main__":
    source = EncryptionDecorator(CompressionDecorator(FileDataSource()))
    source.write_data("SuperSecretPassword123")
