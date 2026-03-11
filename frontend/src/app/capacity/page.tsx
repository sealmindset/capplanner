"use client";

import { Header } from "@/components/header";
import { CapacityGauge } from "@/components/capacity-gauge";
import { Users, Filter } from "lucide-react";

interface TeamMember {
  name: string;
  role: string;
  allocation: number;
  projects: string[];
  hoursLogged: number;
  hoursAvailable: number;
}

const mockTeamMembers: TeamMember[] = [
  { name: "Sarah Chen", role: "Senior Engineer", allocation: 100, projects: ["Cloud Migration"], hoursLogged: 38, hoursAvailable: 40 },
  { name: "Marcus Johnson", role: "Staff Engineer", allocation: 80, projects: ["Cloud Migration", "Tech Debt"], hoursLogged: 32, hoursAvailable: 40 },
  { name: "Priya Patel", role: "Engineer", allocation: 100, projects: ["Mobile Redesign"], hoursLogged: 40, hoursAvailable: 40 },
  { name: "James Wilson", role: "Senior Engineer", allocation: 60, projects: ["Data Pipeline"], hoursLogged: 24, hoursAvailable: 40 },
  { name: "Lisa Kim", role: "Tech Lead", allocation: 50, projects: ["Cloud Migration", "Architecture Review"], hoursLogged: 36, hoursAvailable: 40 },
];

export default function CapacityPage() {
  return (
    <div>
      <Header title="Team Capacity" subtitle="Real-time view of team allocation and availability" />

      <div className="space-y-6 p-6">
        {/* Filters */}
        <div className="flex items-center gap-4">
          <button className="flex items-center gap-2 rounded-md border px-3 py-2 text-sm hover:bg-accent">
            <Filter className="h-4 w-4" />
            Filter by Team
          </button>
          <button className="flex items-center gap-2 rounded-md border px-3 py-2 text-sm hover:bg-accent">
            <Users className="h-4 w-4" />
            Filter by Role
          </button>
          <select className="rounded-md border px-3 py-2 text-sm">
            <option>Current Sprint</option>
            <option>Next Sprint</option>
            <option>This Quarter</option>
          </select>
        </div>

        {/* Team Summary Gauges */}
        <div className="grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-4">
          <CapacityGauge label="Platform Engineering" utilization={92} allocated={18} available={2} />
          <CapacityGauge label="Mobile Team" utilization={65} allocated={10} available={5} />
          <CapacityGauge label="Data & Analytics" utilization={88} allocated={14} available={2} />
          <CapacityGauge label="DevOps / SRE" utilization={78} allocated={8} available={2} />
        </div>

        {/* Individual Members */}
        <div>
          <h2 className="mb-4 text-lg font-semibold">Team Members</h2>
          <div className="rounded-lg border bg-card">
            <table className="w-full">
              <thead>
                <tr className="border-b text-left text-sm text-muted-foreground">
                  <th className="px-4 py-3 font-medium">Name</th>
                  <th className="px-4 py-3 font-medium">Role</th>
                  <th className="px-4 py-3 font-medium">Allocation</th>
                  <th className="px-4 py-3 font-medium">Projects</th>
                  <th className="px-4 py-3 font-medium">Hours (Logged / Available)</th>
                  <th className="px-4 py-3 font-medium">Status</th>
                </tr>
              </thead>
              <tbody>
                {mockTeamMembers.map((member) => (
                  <tr key={member.name} className="border-b last:border-0">
                    <td className="px-4 py-3 text-sm font-medium">{member.name}</td>
                    <td className="px-4 py-3 text-sm text-muted-foreground">{member.role}</td>
                    <td className="px-4 py-3 text-sm">{member.allocation}%</td>
                    <td className="px-4 py-3 text-sm">
                      {member.projects.map((p) => (
                        <span key={p} className="mr-1 rounded bg-secondary px-2 py-0.5 text-xs">{p}</span>
                      ))}
                    </td>
                    <td className="px-4 py-3 text-sm">{member.hoursLogged} / {member.hoursAvailable}</td>
                    <td className="px-4 py-3">
                      <span className={`rounded px-2 py-1 text-xs font-medium ${
                        member.allocation >= 100 ? "bg-red-100 text-red-700" :
                        member.allocation >= 80 ? "bg-yellow-100 text-yellow-700" :
                        "bg-green-100 text-green-700"
                      }`}>
                        {member.allocation >= 100 ? "Full" : member.allocation >= 80 ? "Near Full" : "Available"}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
}
