"use client";

import { Header } from "@/components/header";
import { AlertTriangle, Bell, CheckCircle, Clock, Brain } from "lucide-react";

interface Alert {
  id: string;
  severity: "critical" | "warning" | "info";
  title: string;
  description: string;
  team: string;
  timestamp: string;
  aiClassification: string;
  acknowledged: boolean;
}

const mockAlerts: Alert[] = [
  {
    id: "1",
    severity: "critical",
    title: "Platform Engineering over capacity",
    description: "Team utilization at 92% with Cloud Migration Phase 2 starting in 3 weeks. Predicted shortfall of 6 engineers.",
    team: "Platform Engineering",
    timestamp: "2 hours ago",
    aiClassification: "Capacity Gap - Immediate action required",
    acknowledged: false,
  },
  {
    id: "2",
    severity: "warning",
    title: "Data & Analytics approaching limit",
    description: "Team at 88% utilization. Pipeline Upgrade commitment in May will push past capacity.",
    team: "Data & Analytics",
    timestamp: "1 day ago",
    aiClassification: "Trending Risk - 4 weeks to address",
    acknowledged: false,
  },
  {
    id: "3",
    severity: "warning",
    title: "Contractor budget overrun - Platform",
    description: "Platform Engineering contractor spend is $40K over monthly budget.",
    team: "Platform Engineering",
    timestamp: "2 days ago",
    aiClassification: "Budget Alert - Review with Finance",
    acknowledged: true,
  },
  {
    id: "4",
    severity: "info",
    title: "QA team significantly under-utilized",
    description: "QA & Testing at 45% utilization. Resources available for reallocation.",
    team: "QA & Testing",
    timestamp: "3 days ago",
    aiClassification: "Optimization Opportunity",
    acknowledged: true,
  },
];

const severityConfig = {
  critical: { icon: AlertTriangle, bg: "border-red-200 bg-red-50", iconColor: "text-red-500", badge: "bg-red-100 text-red-700" },
  warning: { icon: Clock, bg: "border-yellow-200 bg-yellow-50", iconColor: "text-yellow-500", badge: "bg-yellow-100 text-yellow-700" },
  info: { icon: Bell, bg: "border-blue-200 bg-blue-50", iconColor: "text-blue-500", badge: "bg-blue-100 text-blue-700" },
};

export default function AlertsPage() {
  return (
    <div>
      <Header title="Alerts & Notifications" subtitle="AI-classified capacity and cost alerts" />

      <div className="space-y-6 p-6">
        {/* Summary */}
        <div className="flex gap-4">
          <div className="flex items-center gap-2 rounded-md bg-red-100 px-3 py-2 text-sm font-medium text-red-700">
            <AlertTriangle className="h-4 w-4" /> 1 Critical
          </div>
          <div className="flex items-center gap-2 rounded-md bg-yellow-100 px-3 py-2 text-sm font-medium text-yellow-700">
            <Clock className="h-4 w-4" /> 2 Warnings
          </div>
          <div className="flex items-center gap-2 rounded-md bg-blue-100 px-3 py-2 text-sm font-medium text-blue-700">
            <Bell className="h-4 w-4" /> 1 Info
          </div>
        </div>

        {/* Alert List */}
        <div className="space-y-4">
          {mockAlerts.map((alert) => {
            const config = severityConfig[alert.severity];
            const Icon = config.icon;
            return (
              <div key={alert.id} className={`rounded-lg border p-4 ${config.bg} ${alert.acknowledged ? "opacity-60" : ""}`}>
                <div className="flex items-start justify-between">
                  <div className="flex items-start gap-3">
                    <Icon className={`mt-0.5 h-5 w-5 ${config.iconColor}`} />
                    <div>
                      <div className="flex items-center gap-2">
                        <h3 className="font-semibold">{alert.title}</h3>
                        {alert.acknowledged && <CheckCircle className="h-4 w-4 text-green-500" />}
                      </div>
                      <p className="mt-1 text-sm">{alert.description}</p>
                      <div className="mt-2 flex items-center gap-2">
                        <Brain className="h-3 w-3 text-primary" />
                        <span className="text-xs font-medium text-primary">{alert.aiClassification}</span>
                      </div>
                    </div>
                  </div>
                  <div className="text-right">
                    <span className={`rounded px-2 py-1 text-xs font-medium ${config.badge}`}>
                      {alert.severity}
                    </span>
                    <p className="mt-1 text-xs text-muted-foreground">{alert.timestamp}</p>
                  </div>
                </div>
                {!alert.acknowledged && (
                  <div className="mt-3 flex gap-2">
                    <button className="rounded-md border px-3 py-1 text-xs hover:bg-white/50">Acknowledge</button>
                    <button className="rounded-md bg-primary px-3 py-1 text-xs text-primary-foreground hover:bg-primary/90">View Details</button>
                  </div>
                )}
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
}
