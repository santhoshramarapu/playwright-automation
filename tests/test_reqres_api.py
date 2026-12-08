import pytest


@pytest.mark.api
def test_reqres_user_pipelines(api_client):
    get_res = api_client.get_users(page=2)
    assert get_res.status == 200, f"GET users failed: {get_res.status}"
    payload = get_res.json()
    assert "data" in payload

    post_res = api_client.create_user("Aiden", "Lead QA")
    assert post_res.status == 201, f"POST create user failed: {post_res.status}"
    response_data = post_res.json()
    assert response_data["name"] == "Aiden"
    assert response_data["job"] == "Lead QA"
