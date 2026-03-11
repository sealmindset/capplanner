"use client";

import { Header } from "@/components/header";
import { StatCard } from "@/components/stat-card";
import { DollarSign, TrendingDown, TrendingUp, Brain, PieChart } from "lucide-react";

export default function CostsPage() {
  return (
    <div>
      <Header title="Cost Analysis" subtitle="Financial impact of capacity decisions" />

      <div className="space-y-6 p-6">
        {/* Cost Metrics */}
        <div className="grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-4">
          <StatCard title="Monthly Labor Cost" value="$2.4M" change="-5% vs budget" changeType="positive" icon={DollarSign} />
          <StatCard title="Cost per Story Point" value="$847" change="-12% YoY" changeType="positive" icon={TrendingDown} />
          <StatCard title="Contractor Spend" value="$340K" change="+8% this quarter" changeType="negative" icon={TrendingUp} />
          <StatCard title="Projected Q2 Total" value="$7.8M" change="On budget" changeType="positive" icon={PieChart} />
        </div>

        {/* AI Cost Optimization */}
        <div className="rounded-lg border border-primary/20 bg-primary/5 p-4">
          <div className="flex items-start gap-3">
            <Brain className="mt-0.5 h-5 w-5 text-primary" />
            <div>
              <h3 className="font-semibold text-primary">AI Cost Optimization Suggestions</h3>
              <ul className="mt-2 space-y-2 text-sm text-muted-foreground">
                <li>Convert 2 long-term contractor positions to FTE: saves ~$180K/year</li>
                <li>Redistribute QA team (45% utilized) to reduce overtime in Platform: saves ~$25K/month</li>
                <li>Defer non-critical tech debt to Q3 to avoid contractor augmentation: saves ~$120K</li>
              </ul>
            </div>
          </div>
        </div>

        {/* Cost by Team */}
        <div>
          <h2 className="mb-4 text-lg font-semibold">Cost by Team</h2>
          <div className="rounded-lg border bg-card">
            <table className="w-full">
              <thead>
                <tr className="border-b text-left text-sm text-muted-foreground">
                  <th className="px-4 py-3 font-medium">Team</th>
                  <th className="px-4 py-3 font-medium">FTE Cost</th>
                  <th className="px-4 py-3 font-medium">Contractor Cost</th>
                  <th className="px-4 py-3 font-medium">Total</th>
                  <th className="px-4 py-3 font-medium">Budget</th>
                  <th className="px-4 py-3 font-medium">Variance</th>
                </tr>
              </thead>
              <tbody>
                <tr className="border-b">
                  <td className="px-4 py-3 text-sm font-medium">Platform Engineering</td>
                  <td className="px-4 py-3 text-sm">$720K</td>
                  <td className="px-4 py-3 text-sm">$120K</td>
                  <td className="px-4 py-3 text-sm font-medium">$840K</td>
                  <td className="px-4 py-3 text-sm">$800K</td>
                  <td className="px-4 py-3"><span className="text-sm text-red-500">+$40K</span></td>
                </tr>
                <tr className="border-b">
                  <td className="px-4 py-3 text-sm font-medium">Mobile Team</td>
                  <td className="px-4 py-3 text-sm">$480K</td>
                  <td className="px-4 py-3 text-sm">$60K</td>
                  <td className="px-4 py-3 text-sm font-medium">$540K</td>
                  <td className="px-4 py-3 text-sm">$600K</td>
                  <td className="px-4 py-3"><span className="text-sm text-green-500">-$60K</span></td>
                </tr>
                <tr className="border-b">
                  <td className="px-4 py-3 text-sm font-medium">Data & Analytics</td>
                  <td className="px-4 py-3 text-sm">$560K</td>
                  <td className="px-4 py-3 text-sm">$80K</td>
                  <td className="px-4 py-3 text-sm font-medium">$640K</td>
                  <td className="px-4 py-3 text-sm">$650K</td>
                  <td className="px-4 py-3"><span className="text-sm text-green-500">-$10K</span></td>
                </tr>
                <tr>
                  <td className="px-4 py-3 text-sm font-medium">DevOps / SRE</td>
                  <td className="px-4 py-3 text-sm">$320K</td>
                  <td className="px-4 py-3 text-sm">$80K</td>
                  <td className="px-4 py-3 text-sm font-medium">$400K</td>
                  <td className="px-4 py-3 text-sm">$380K</td>
                  <td className="px-4 py-3"><span className="text-sm text-red-500">+$20K</span></td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
}
