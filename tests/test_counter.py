import slint_testing
from slint_testing import AccessibleRole


def test_increase_value(window: slint_testing.Window):
    button = (
        window.query_descendants()
        .match_accessible_role(AccessibleRole.Button)
        .match_accessible_label("Increase value")
        .find_one()
    )
    counter = (
        window.query_descendants().match_accessible_label("Counter: 42").find_one()
    )

    button.invoke_accessible_default_action()

    assert counter.accessible_label == "Counter: 43"
