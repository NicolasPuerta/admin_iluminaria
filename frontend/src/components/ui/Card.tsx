import type { ReactNode } from "react";
import { cn } from "@/utils/cn";

export interface CardProps {
  title?: string;
  children: ReactNode;
  className?: string;
}

export function Card({ title, children, className }: CardProps) {
  return (
    <section className={cn("card", className)}>
      {title && <h2 className="card-title">{title}</h2>}
      {children}
    </section>
  );
}
