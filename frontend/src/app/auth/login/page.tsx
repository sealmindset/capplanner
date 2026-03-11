"use client";

import { Brain } from "lucide-react";

export default function LoginPage() {
  return (
    <div className="flex min-h-screen items-center justify-center bg-gradient-to-br from-primary/5 to-primary/10">
      <div className="w-full max-w-md rounded-lg border bg-card p-8 shadow-lg">
        <div className="mb-8 text-center">
          <Brain className="mx-auto mb-4 h-12 w-12 text-primary" />
          <h1 className="text-2xl font-bold">CapPlanner</h1>
          <p className="mt-2 text-sm text-muted-foreground">
            Intelligent Capacity Planning
          </p>
        </div>

        <button
          onClick={() => (window.location.href = "/api/v1/auth/login")}
          className="flex w-full items-center justify-center gap-3 rounded-md bg-primary px-4 py-3 text-sm font-medium text-primary-foreground transition-colors hover:bg-primary/90"
        >
          <svg className="h-5 w-5" viewBox="0 0 21 21" fill="currentColor">
            <path d="M0 0h10v10H0zM11 0h10v10H11zM0 11h10v10H0zM11 11h10v10H11z" />
          </svg>
          Sign in with Microsoft
        </button>

        <p className="mt-6 text-center text-xs text-muted-foreground">
          Sign in with your company Microsoft account to access CapPlanner.
        </p>
      </div>
    </div>
  );
}
