export type Role = "super_admin" | "director" | "manager" | "finance";

export type Permission =
  | "dashboard:read"
  | "capacity:read"
  | "capacity:write"
  | "forecast:read"
  | "forecast:run"
  | "scenarios:read"
  | "scenarios:create"
  | "costs:read"
  | "costs:approve"
  | "alerts:read"
  | "alerts:manage"
  | "reports:read"
  | "reports:create"
  | "users:read"
  | "users:write"
  | "settings:read"
  | "settings:write"
  | "integrations:read"
  | "integrations:write"
  | "ai:read"
  | "ai:write"
  | "prompts:read"
  | "prompts:write"
  | "prompts:delete"
  | "prompts:admin";

const ROLE_PERMISSIONS: Record<Role, Permission[] | ["*"]> = {
  super_admin: ["*"],
  director: [
    "dashboard:read", "capacity:read", "capacity:write",
    "forecast:read", "forecast:run", "scenarios:read", "scenarios:create",
    "costs:read", "costs:approve", "alerts:read", "alerts:manage",
    "reports:read", "reports:create", "users:read", "settings:read",
    "settings:write", "integrations:read", "ai:read",
  ],
  manager: [
    "dashboard:read", "capacity:read", "capacity:write",
    "forecast:read", "forecast:run", "scenarios:read", "scenarios:create",
    "alerts:read", "reports:read", "reports:create", "ai:read",
  ],
  finance: [
    "dashboard:read", "capacity:read",
    "costs:read", "costs:approve",
    "reports:read", "reports:create", "ai:read",
  ],
};

export function hasPermission(role: Role, permission: Permission): boolean {
  const permissions = ROLE_PERMISSIONS[role];
  if (!permissions) return false;
  if (permissions[0] === "*") return true;
  return (permissions as Permission[]).includes(permission);
}

export function getUserPermissions(role: Role): Permission[] {
  const permissions = ROLE_PERMISSIONS[role];
  if (!permissions) return [];
  if (permissions[0] === "*") {
    return Object.values(ROLE_PERMISSIONS)
      .flat()
      .filter((p) => p !== "*") as Permission[];
  }
  return permissions as Permission[];
}
