import pytest


@pytest.mark.ui
def test_end_to_end_blinkit_order(ui_flow):
    # Step 1: Access Platform and Login
    ui_flow["login"].navigate("https://blinkit.com")
    ui_flow["login"].login_with_otp_bypass("9876543210", "1234")

    # Step 2: Search Item & Cart Processing
    ui_flow["search"].search_and_add_first_item("Amul Butter")
    total_amount = ui_flow["cart"].verify_totals_and_proceed()

    # Step 3: Financial & Address Checks
    assert total_amount > 0.0, "Cart total calculations invalid"
    ui_flow["checkout"].validate_address_and_order("Hitech City, Hyderabad")
