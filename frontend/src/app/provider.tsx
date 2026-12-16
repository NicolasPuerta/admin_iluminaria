import { Suspense, type ReactNode } from "react";
import { BrowserRouter } from "react-router-dom";
import { ErrorBoundary } from "@/components/errors/ErrorBoundary";

interface AppProviderProps {
  children: ReactNode;
}

export function AppProvider({ children }: AppProviderProps) {
  return (
    <ErrorBoundary>
      <BrowserRouter>
        <Suspense fallback={<div className="page">Cargando...</div>}>
          {children}
        </Suspense>
      </BrowserRouter>
    </ErrorBoundary>
  );
}
