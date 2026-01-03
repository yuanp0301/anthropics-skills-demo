import unittest

from anthropics.skills import SkillRegistry


class SkillRegistryTests(unittest.TestCase):
    def test_register_and_invoke_skill(self) -> None:
        registry = SkillRegistry()

        @registry.register("echo", "Return provided text")
        def echo(text: str) -> str:
            return text

        self.assertEqual(registry.names(), ["echo"])
        self.assertEqual(registry.invoke("echo", text="hello"), "hello")

    def test_describe_lists_registered_skills(self) -> None:
        registry = SkillRegistry()

        @registry.register("foo", "Foo description")
        def foo() -> str:
            return "foo"

        descriptions = list(registry.describe())
        self.assertEqual(descriptions, ["- foo: Foo description"])


if __name__ == "__main__":
    unittest.main()
