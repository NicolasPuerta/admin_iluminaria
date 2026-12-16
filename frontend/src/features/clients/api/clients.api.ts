import { apiClient } from "@/lib/api-client";
import type { Client } from "../types/client.types";

export const clientsApi = {
  list: () => apiClient.get<Client[]>("/clients"),
  getById: (id: number) => apiClient.get<Client>(`/clients/${id}`),
};
