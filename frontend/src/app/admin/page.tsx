"use client";

import { Header } from "@/components/header";
import { Settings, Users, Link as LinkIcon, Database, Shield, Brain } from "lucide-react";
import Link from "next/link";

const adminSections = [
  {
    title: "User Management",
    description: "Manage users, roles, and permissions",
    icon: Users,
    href: "/admin/users",
  },
  {
    title: "Integrations",
    description: "Configure Jira, Oracle EBS, Tempo, and Entra ID connections",
    icon: LinkIcon,
    href: "/admin/integrations",
  },
  {
    title: "AI Management",
    description: "Manage AI prompts, models, and analytics",
    icon: Brain,
    href: "/admin/ai",
  },
  {
    title: "Data Sources",
    description: "Configure data sync schedules and mappings",
    icon: Database,
    href: "/admin/data",
  },
  {
    title: "Security & Audit",
    description: "View audit logs, manage security settings",
    icon: Shield,
    href: "/admin/security",
  },
  {
    title: "System Settings",
    description: "General configuration, notification rules, thresholds",
    icon: Settings,
    href: "/admin/settings",
  },
];

export default function AdminPage() {
  return (
    <div>
      <Header title="Admin Panel" subtitle="System configuration and management" />

      <div className="space-y-6 p-6">
        <div className="grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-3">
          {adminSections.map((section) => (
            <Link
              key={section.title}
              href={section.href}
              className="rounded-lg border bg-card p-6 transition-colors hover:border-primary/50 hover:bg-accent/50"
            >
              <section.icon className="mb-3 h-8 w-8 text-primary" />
              <h3 className="font-semibold">{section.title}</h3>
              <p className="mt-1 text-sm text-muted-foreground">{section.description}</p>
            </Link>
          ))}
        </div>

        {/* Integration Status */}
        <div>
          <h2 className="mb-4 text-lg font-semibold">Integration Status</h2>
          <div className="rounded-lg border bg-card">
            <table className="w-full">
              <thead>
                <tr className="border-b text-left text-sm text-muted-foreground">
                  <th className="px-4 py-3 font-medium">Integration</th>
                  <th className="px-4 py-3 font-medium">Status</th>
                  <th className="px-4 py-3 font-medium">Last Sync</th>
                  <th className="px-4 py-3 font-medium">Records</th>
                </tr>
              </thead>
              <tbody>
                <tr className="border-b">
                  <td className="px-4 py-3 text-sm font-medium">Jira</td>
                  <td className="px-4 py-3"><span className="rounded bg-green-100 px-2 py-1 text-xs font-medium text-green-700">Connected</span></td>
                  <td className="px-4 py-3 text-sm text-muted-foreground">10 min ago</td>
                  <td className="px-4 py-3 text-sm">12,847 issues</td>
                </tr>
                <tr className="border-b">
                  <td className="px-4 py-3 text-sm font-medium">Oracle EBS</td>
                  <td className="px-4 py-3"><span className="rounded bg-green-100 px-2 py-1 text-xs font-medium text-green-700">Connected</span></td>
                  <td className="px-4 py-3 text-sm text-muted-foreground">1 hour ago</td>
                  <td className="px-4 py-3 text-sm">3,241 records</td>
                </tr>
                <tr className="border-b">
                  <td className="px-4 py-3 text-sm font-medium">Tempo</td>
                  <td className="px-4 py-3"><span className="rounded bg-green-100 px-2 py-1 text-xs font-medium text-green-700">Connected</span></td>
                  <td className="px-4 py-3 text-sm text-muted-foreground">30 min ago</td>
                  <td className="px-4 py-3 text-sm">48,392 timesheets</td>
                </tr>
                <tr>
                  <td className="px-4 py-3 text-sm font-medium">Entra ID</td>
                  <td className="px-4 py-3"><span className="rounded bg-green-100 px-2 py-1 text-xs font-medium text-green-700">Connected</span></td>
                  <td className="px-4 py-3 text-sm text-muted-foreground">5 min ago</td>
                  <td className="px-4 py-3 text-sm">1,247 users</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
}
