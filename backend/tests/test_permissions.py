from app.core.permissions import has_permission, Role


def test_super_admin_has_all_permissions():
    assert has_permission("super_admin", "dashboard:read")
    assert has_permission("super_admin", "users:write")
    assert has_permission("super_admin", "settings:write")
    assert has_permission("super_admin", "prompts:admin")


def test_director_permissions():
    assert has_permission("director", "dashboard:read")
    assert has_permission("director", "capacity:write")
    assert has_permission("director", "costs:approve")
    assert not has_permission("director", "users:write")
    assert not has_permission("director", "prompts:admin")


def test_manager_permissions():
    assert has_permission("manager", "dashboard:read")
    assert has_permission("manager", "forecast:run")
    assert has_permission("manager", "scenarios:create")
    assert not has_permission("manager", "costs:approve")
    assert not has_permission("manager", "settings:write")


def test_finance_permissions():
    assert has_permission("finance", "costs:read")
    assert has_permission("finance", "costs:approve")
    assert has_permission("finance", "reports:create")
    assert not has_permission("finance", "capacity:write")
    assert not has_permission("finance", "scenarios:create")


def test_invalid_role():
    assert not has_permission("nonexistent_role", "dashboard:read")
