from __future__ import annotations


class ServiceNames:
    SKILLSAGENT = "skillsagent"
    AUTH = "auth"
    MICROVM = "microvm"
    FILESYSTEM = "filesystem"
    CREDENTIALS = "credentials"
    BILLING = "billing"

    @classmethod
    def get_all_names(cls) -> list[str]:
        return [
            cls.SKILLSAGENT,
            cls.AUTH,
            cls.MICROVM,
            cls.FILESYSTEM,
            cls.CREDENTIALS,
            cls.BILLING,
        ]

    @classmethod
    def is_valid_service(cls, name: str) -> bool:
        return name in cls.get_all_names()


class ServiceVersions:
    V1 = "1.0"

    @classmethod
    def get_version_for_service(cls, service_name: str) -> str:
        return cls.V1
