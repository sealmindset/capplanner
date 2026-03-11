import { type ClassValue, clsx } from "clsx";
import { twMerge } from "tailwind-merge";

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

export function formatPercent(value: number): string {
  return `${Math.round(value)}%`;
}

export function formatCurrency(value: number): string {
  return new Intl.NumberFormat("en-US", {
    style: "currency",
    currency: "USD",
    minimumFractionDigits: 0,
    maximumFractionDigits: 0,
  }).format(value);
}

export function capacityColor(utilization: number): string {
  if (utilization >= 90) return "text-red-500";
  if (utilization >= 75) return "text-yellow-500";
  return "text-green-500";
}

export function capacityBgColor(utilization: number): string {
  if (utilization >= 90) return "bg-red-500";
  if (utilization >= 75) return "bg-yellow-500";
  return "bg-green-500";
}
