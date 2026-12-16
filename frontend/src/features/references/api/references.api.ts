import { apiClient } from "@/lib/api-client";
import type { Reference } from "../types/reference.types";

export const referencesApi = {
  list: () => apiClient.get<Reference[]>("/references"),
};
