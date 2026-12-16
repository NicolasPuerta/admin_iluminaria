import { apiClient } from "@/lib/api-client";
import type { City, Neighborhood } from "../types/location.types";

export const locationsApi = {
  listCities: () => apiClient.get<City[]>("/locations/cities"),
  listNeighborhoods: (cityId?: number) =>
    apiClient.get<Neighborhood[]>(
      cityId !== undefined ? `/locations/neighborhoods?city_id=${cityId}` : "/locations/neighborhoods",
    ),
};
