"use client";

import { Header } from "@/components/header";
import { GitBranch, Plus, Play, Brain } from "lucide-react";

interface Scenario {
  id: string;
  name: string;
  description: string;
  status: "draft" | "running" | "complete";
  impact: string;
  createdBy: string;
  date: string;
}

const mockScenarios: Scenario[] = [
  {
    id: "1",
    name: "Add 2 Contractors to Platform",
    description: "What if we add 2 senior contractors to Platform Engineering starting April 1?",
    status: "complete",
    impact: "Eliminates Sprint 24 gap. Cost: +$60K/month. ROI positive by Sprint 26.",
    createdBy: "Rob Vance",
    date: "2026-03-08",
  },
  {
    id: "2",
    name: "Defer Mobile Redesign to Q3",
    description: "What if we push Mobile App Redesign from Q2 to Q3?",
    status: "complete",
    impact: "Frees 4 engineers for Cloud Migration. Delays revenue impact by ~$200K. Net positive.",
    createdBy: "Sarah Chen",
    date: "2026-03-07",
  },
  {
    id: "3",
    name: "10% Across-the-Board Reduction",
    description: "What if headcount is reduced 10% across all teams?",
    status: "running",
    impact: "Analyzing...",
    createdBy: "Finance Team",
    date: "2026-03-10",
  },
];

export default function ScenariosPage() {
  return (
    <div>
      <Header title="Scenario Modeler" subtitle="What-if simulations powered by AI" />

      <div className="space-y-6 p-6">
        {/* Actions */}
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-4">
            <select className="rounded-md border px-3 py-2 text-sm">
              <option>All Scenarios</option>
              <option>My Scenarios</option>
              <option>Completed</option>
              <option>In Progress</option>
            </select>
          </div>
          <button className="flex items-center gap-2 rounded-md bg-primary px-4 py-2 text-sm text-primary-foreground hover:bg-primary/90">
            <Plus className="h-4 w-4" />
            New Scenario
          </button>
        </div>

        {/* Quick Scenario Builder */}
        <div className="rounded-lg border bg-card p-6">
          <h2 className="mb-4 flex items-center gap-2 text-lg font-semibold">
            <Brain className="h-5 w-5 text-primary" />
            Quick Scenario
          </h2>
          <p className="mb-4 text-sm text-muted-foreground">
            Describe a scenario in plain English and AI will model the impact on capacity, cost, and timelines.
          </p>
          <div className="flex gap-3">
            <input
              type="text"
              placeholder="e.g., What if we hire 3 engineers and delay Project X by 2 sprints?"
              className="flex-1 rounded-md border bg-background px-4 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-primary"
            />
            <button className="flex items-center gap-2 rounded-md bg-primary px-4 py-2 text-sm text-primary-foreground hover:bg-primary/90">
              <Play className="h-4 w-4" />
              Model It
            </button>
          </div>
        </div>

        {/* Scenario List */}
        <div>
          <h2 className="mb-4 text-lg font-semibold">Scenarios</h2>
          <div className="space-y-4">
            {mockScenarios.map((scenario) => (
              <div key={scenario.id} className="rounded-lg border bg-card p-6">
                <div className="flex items-start justify-between">
                  <div className="flex items-start gap-3">
                    <GitBranch className="mt-1 h-5 w-5 text-primary" />
                    <div>
                      <h3 className="font-semibold">{scenario.name}</h3>
                      <p className="mt-1 text-sm text-muted-foreground">{scenario.description}</p>
                    </div>
                  </div>
                  <span className={`rounded px-2 py-1 text-xs font-medium ${
                    scenario.status === "complete" ? "bg-green-100 text-green-700" :
                    scenario.status === "running" ? "bg-blue-100 text-blue-700" :
                    "bg-secondary text-muted-foreground"
                  }`}>
                    {scenario.status === "complete" ? "Complete" : scenario.status === "running" ? "Running..." : "Draft"}
                  </span>
                </div>
                {scenario.status !== "draft" && (
                  <div className="mt-4 rounded-md bg-secondary/50 p-3">
                    <p className="text-sm">
                      <span className="font-medium">AI Analysis: </span>
                      {scenario.impact}
                    </p>
                  </div>
                )}
                <div className="mt-3 flex items-center gap-4 text-xs text-muted-foreground">
                  <span>By {scenario.createdBy}</span>
                  <span>{scenario.date}</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
