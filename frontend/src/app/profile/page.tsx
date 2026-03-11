"use client";

import { Header } from "@/components/header";
import { User, Shield, Clock, Bell } from "lucide-react";

export default function ProfilePage() {
  return (
    <div>
      <Header title="Profile" subtitle="Your account settings" />

      <div className="space-y-6 p-6">
        <div className="rounded-lg border bg-card p-6">
          <div className="flex items-center gap-4">
            <div className="flex h-16 w-16 items-center justify-center rounded-full bg-primary text-2xl font-bold text-primary-foreground">
              RV
            </div>
            <div>
              <h2 className="text-xl font-bold">Rob Vance</h2>
              <p className="text-sm text-muted-foreground">rob.vance@sleepnumber.com</p>
              <div className="mt-1 flex items-center gap-2">
                <Shield className="h-4 w-4 text-primary" />
                <span className="text-sm font-medium text-primary">Super Admin</span>
              </div>
            </div>
          </div>
        </div>

        <div className="grid grid-cols-1 gap-6 md:grid-cols-2">
          <div className="rounded-lg border bg-card p-6">
            <h3 className="mb-4 flex items-center gap-2 font-semibold">
              <User className="h-5 w-5" /> Account Info
            </h3>
            <dl className="space-y-3">
              <div>
                <dt className="text-sm text-muted-foreground">Name</dt>
                <dd className="text-sm font-medium">Rob Vance</dd>
              </div>
              <div>
                <dt className="text-sm text-muted-foreground">Email</dt>
                <dd className="text-sm font-medium">rob.vance@sleepnumber.com</dd>
              </div>
              <div>
                <dt className="text-sm text-muted-foreground">Department</dt>
                <dd className="text-sm font-medium">Enterprise AI & Security</dd>
              </div>
              <div>
                <dt className="text-sm text-muted-foreground">Auth Provider</dt>
                <dd className="text-sm font-medium">Azure AD (Entra ID)</dd>
              </div>
            </dl>
          </div>

          <div className="rounded-lg border bg-card p-6">
            <h3 className="mb-4 flex items-center gap-2 font-semibold">
              <Bell className="h-5 w-5" /> Notification Preferences
            </h3>
            <div className="space-y-3">
              <label className="flex items-center justify-between">
                <span className="text-sm">Critical capacity alerts</span>
                <input type="checkbox" defaultChecked className="h-4 w-4 rounded" />
              </label>
              <label className="flex items-center justify-between">
                <span className="text-sm">Budget overrun warnings</span>
                <input type="checkbox" defaultChecked className="h-4 w-4 rounded" />
              </label>
              <label className="flex items-center justify-between">
                <span className="text-sm">Forecast updates</span>
                <input type="checkbox" defaultChecked className="h-4 w-4 rounded" />
              </label>
              <label className="flex items-center justify-between">
                <span className="text-sm">Weekly digest</span>
                <input type="checkbox" defaultChecked className="h-4 w-4 rounded" />
              </label>
            </div>
          </div>

          <div className="rounded-lg border bg-card p-6">
            <h3 className="mb-4 flex items-center gap-2 font-semibold">
              <Clock className="h-5 w-5" /> Recent Activity
            </h3>
            <div className="space-y-3 text-sm">
              <div className="flex justify-between">
                <span>Ran demand forecast</span>
                <span className="text-muted-foreground">2 hours ago</span>
              </div>
              <div className="flex justify-between">
                <span>Created scenario: Add 2 Contractors</span>
                <span className="text-muted-foreground">Yesterday</span>
              </div>
              <div className="flex justify-between">
                <span>Generated Q1 Capacity Report</span>
                <span className="text-muted-foreground">Mar 8</span>
              </div>
              <div className="flex justify-between">
                <span>Acknowledged Platform alert</span>
                <span className="text-muted-foreground">Mar 7</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
