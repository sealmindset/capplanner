"use client";

import { Header } from "@/components/header";
import { StatCard } from "@/components/stat-card";
import { CapacityGauge } from "@/components/capacity-gauge";
import { Users, TrendingUp, AlertTriangle, DollarSign, Brain, Clock } from "lucide-react";

export default function DashboardPage() {
  return (
    <div>
      <Header title="Dashboard" subtitle="Capacity overview across all teams" />

      <div className="space-y-6 p-6">
        {/* Key Metrics */}
        <div className="grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-4">
          <StatCard
            title="Total Headcount"
            value="247"
            change="+12 this quarter"
            changeType="positive"
            icon={Users}
          />
          <StatCard
            title="Avg Utilization"
            value="78%"
            change="+3% vs last month"
            changeType="neutral"
            icon={TrendingUp}
          />
          <StatCard
            title="At-Risk Teams"
            value="3"
            change="2 critical"
            changeType="negative"
            icon={AlertTriangle}
          />
          <StatCard
            title="Monthly Burn Rate"
            value="$2.4M"
            change="-5% vs budget"
            changeType="positive"
            icon={DollarSign}
          />
        </div>

        {/* AI Insights Banner */}
        <div className="rounded-lg border border-primary/20 bg-primary/5 p-4">
          <div className="flex items-start gap-3">
            <Brain className="mt-0.5 h-5 w-5 text-primary" />
            <div>
              <h3 className="font-semibold text-primary">AI Insight</h3>
              <p className="mt-1 text-sm text-muted-foreground">
                Based on current sprint velocity and upcoming project commitments, the Platform team
                will be over capacity by Sprint 24 (approx. 3 weeks). Consider redistributing 2
                backend engineers from the Mobile team, which is trending 15% under capacity.
              </p>
            </div>
          </div>
        </div>

        {/* Team Capacity Overview */}
        <div>
          <h2 className="mb-4 text-lg font-semibold">Team Capacity</h2>
          <div className="grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-3">
            <CapacityGauge label="Platform Engineering" utilization={92} allocated={18} available={2} />
            <CapacityGauge label="Mobile Team" utilization={65} allocated={10} available={5} />
            <CapacityGauge label="Data & Analytics" utilization={88} allocated={14} available={2} />
            <CapacityGauge label="DevOps / SRE" utilization={78} allocated={8} available={2} />
            <CapacityGauge label="QA & Testing" utilization={45} allocated={6} available={7} />
            <CapacityGauge label="Frontend" utilization={82} allocated={12} available={3} />
          </div>
        </div>

        {/* Upcoming Demand */}
        <div>
          <h2 className="mb-4 text-lg font-semibold">Upcoming Demand</h2>
          <div className="rounded-lg border bg-card">
            <table className="w-full">
              <thead>
                <tr className="border-b text-left text-sm text-muted-foreground">
                  <th className="px-4 py-3 font-medium">Project</th>
                  <th className="px-4 py-3 font-medium">Team</th>
                  <th className="px-4 py-3 font-medium">Start</th>
                  <th className="px-4 py-3 font-medium">Resources Needed</th>
                  <th className="px-4 py-3 font-medium">Risk</th>
                </tr>
              </thead>
              <tbody>
                <tr className="border-b">
                  <td className="px-4 py-3 text-sm font-medium">Cloud Migration Phase 2</td>
                  <td className="px-4 py-3 text-sm">Platform Engineering</td>
                  <td className="px-4 py-3 text-sm">Apr 1</td>
                  <td className="px-4 py-3 text-sm">6 engineers</td>
                  <td className="px-4 py-3"><span className="rounded bg-red-100 px-2 py-1 text-xs font-medium text-red-700">High</span></td>
                </tr>
                <tr className="border-b">
                  <td className="px-4 py-3 text-sm font-medium">Mobile App Redesign</td>
                  <td className="px-4 py-3 text-sm">Mobile Team</td>
                  <td className="px-4 py-3 text-sm">Apr 15</td>
                  <td className="px-4 py-3 text-sm">4 engineers</td>
                  <td className="px-4 py-3"><span className="rounded bg-yellow-100 px-2 py-1 text-xs font-medium text-yellow-700">Medium</span></td>
                </tr>
                <tr>
                  <td className="px-4 py-3 text-sm font-medium">Data Pipeline Upgrade</td>
                  <td className="px-4 py-3 text-sm">Data & Analytics</td>
                  <td className="px-4 py-3 text-sm">May 1</td>
                  <td className="px-4 py-3 text-sm">3 engineers</td>
                  <td className="px-4 py-3"><span className="rounded bg-green-100 px-2 py-1 text-xs font-medium text-green-700">Low</span></td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
}
