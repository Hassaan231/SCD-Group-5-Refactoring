import pytest
from parrot import (
    AfricanParrot,
    EuropeanParrot,
    NorwegianBlueParrot,
    Parrot,
    ParrotType,
    create_parrot,
)


def test_factory_returns_european_parrot():
    assert isinstance(create_parrot(ParrotType.EUROPEAN), EuropeanParrot)


def test_factory_returns_african_parrot():
    assert isinstance(create_parrot(ParrotType.AFRICAN, number_of_coconuts=1), AfricanParrot)


def test_factory_returns_norwegian_blue_parrot():
    assert isinstance(create_parrot(ParrotType.NORWEGIAN_BLUE, voltage=1.0), NorwegianBlueParrot)


def test_unknown_type_raises_value_error():
    with pytest.raises(ValueError):
        create_parrot("not-a-parrot-type")


def test_parrot_is_abstract():
    with pytest.raises(TypeError):
        Parrot()