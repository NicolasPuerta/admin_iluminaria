import { apiClient } from "@/lib/api-client";
import type { Sale } from "../types/sale.types";

export const salesApi = {
  list: () => apiClient.get<Sale[]>("/sales"),
  getById: (id: number) => apiClient.get<Sale>(`/sales/${id}`),
};
