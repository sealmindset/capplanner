"use client";

import { cn, formatPercent, capacityBgColor } from "@/lib/utils";

interface CapacityGaugeProps {
  label: string;
  utilization: number;
  allocated: number;
  available: number;
}

export function CapacityGauge({ label, utilization, allocated, available }: CapacityGaugeProps) {
  return (
    <div className="rounded-lg border bg-card p-4">
      <div className="mb-2 flex items-center justify-between">
        <span className="text-sm font-medium">{label}</span>
        <span className={cn("text-sm font-bold", utilization >= 90 ? "text-red-500" : utilization >= 75 ? "text-yellow-500" : "text-green-500")}>
          {formatPercent(utilization)}
        </span>
      </div>
      <div className="h-2 w-full rounded-full bg-secondary">
        <div
          className={cn("h-2 rounded-full transition-all", capacityBgColor(utilization))}
          style={{ width: `${Math.min(utilization, 100)}%` }}
        />
      </div>
      <div className="mt-2 flex justify-between text-xs text-muted-foreground">
        <span>{allocated} allocated</span>
        <span>{available} available</span>
      </div>
    </div>
  );
}
