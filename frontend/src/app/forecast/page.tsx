"use client";

import { Header } from "@/components/header";
import { Brain, TrendingUp, Calendar, AlertTriangle } from "lucide-react";

export default function ForecastPage() {
  return (
    <div>
      <Header title="Demand Forecast" subtitle="AI-powered predictions based on historical data" />

      <div className="space-y-6 p-6">
        {/* Forecast Controls */}
        <div className="flex items-center gap-4">
          <select className="rounded-md border px-3 py-2 text-sm">
            <option>All Teams</option>
            <option>Platform Engineering</option>
            <option>Mobile Team</option>
            <option>Data & Analytics</option>
          </select>
          <select className="rounded-md border px-3 py-2 text-sm">
            <option>Next 30 days</option>
            <option>Next 60 days</option>
            <option>Next 90 days</option>
            <option>Next 6 months</option>
          </select>
          <button className="flex items-center gap-2 rounded-md bg-primary px-4 py-2 text-sm text-primary-foreground hover:bg-primary/90">
            <Brain className="h-4 w-4" />
            Run Forecast
          </button>
        </div>

        {/* AI Confidence */}
        <div className="rounded-lg border border-primary/20 bg-primary/5 p-4">
          <div className="flex items-start gap-3">
            <Brain className="mt-0.5 h-5 w-5 text-primary" />
            <div>
              <h3 className="font-semibold text-primary">Forecast Confidence: 87%</h3>
              <p className="mt-1 text-sm text-muted-foreground">
                Model trained on 18 months of Jira velocity data, Tempo timesheets, and historical
                hiring patterns. Confidence is high due to stable team composition over the last 2 quarters.
              </p>
            </div>
          </div>
        </div>

        {/* Forecast Chart Placeholder */}
        <div className="rounded-lg border bg-card p-6">
          <h2 className="mb-4 text-lg font-semibold">Projected Capacity vs Demand</h2>
          <div className="flex h-64 items-center justify-center rounded-lg bg-secondary/50">
            <div className="text-center text-muted-foreground">
              <TrendingUp className="mx-auto mb-2 h-12 w-12" />
              <p className="text-sm">Interactive forecast chart</p>
              <p className="text-xs">Capacity supply line vs projected demand with confidence intervals</p>
            </div>
          </div>
        </div>

        {/* Predicted Gaps */}
        <div>
          <h2 className="mb-4 text-lg font-semibold">Predicted Capacity Gaps</h2>
          <div className="space-y-3">
            <div className="flex items-start gap-4 rounded-lg border border-red-200 bg-red-50 p-4">
              <AlertTriangle className="mt-0.5 h-5 w-5 text-red-500" />
              <div>
                <h3 className="font-medium text-red-700">Platform Engineering - Sprint 24 (Apr 7-18)</h3>
                <p className="text-sm text-red-600">
                  Predicted 6 engineer shortfall. Cloud Migration Phase 2 requires 24 engineers, but only 18 will be available.
                  AI recommends: Redistribute 3 engineers from Mobile (trending under-capacity) and defer 1 tech debt initiative.
                </p>
              </div>
            </div>
            <div className="flex items-start gap-4 rounded-lg border border-yellow-200 bg-yellow-50 p-4">
              <Calendar className="mt-0.5 h-5 w-5 text-yellow-500" />
              <div>
                <h3 className="font-medium text-yellow-700">Data & Analytics - May 2026</h3>
                <p className="text-sm text-yellow-600">
                  Predicted 2 data engineer shortfall starting May. Pipeline Upgrade + BAU reporting exceeds team capacity.
                  AI recommends: Start hiring process now (avg 45 days to fill) or negotiate scope reduction with stakeholders.
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
