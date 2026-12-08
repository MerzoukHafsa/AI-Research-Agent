
import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

const API_URL = 'http://127.0.0.1:8000';

export interface ResearchResult {
  report_id: string;
  topic: string;
  report: string;
  analysis: string;
  missing_information: string[];
  research_rounds: number;
  sources: any[];
  fact_checks: any[];
}

export interface ReportsResponse {
  total: number;
  reports: ResearchResult[];
}

@Injectable({
  providedIn: 'root'
})
export class ResearchService {

  private http = inject(HttpClient);

  createResearch(topic: string): Observable<ResearchResult> {
    return this.http.post<ResearchResult>(
      `${API_URL}/research`,
      { topic }
    );
  }

  getReports(): Observable<ReportsResponse> {
    return this.http.get<ReportsResponse>(
      `${API_URL}/reports`
    );
  }

  getReport(id: string): Observable<ResearchResult> {
    return this.http.get<ResearchResult>(
      `${API_URL}/reports/${id}`
    );
  }

  downloadPdf(id: string): Observable<Blob> {
    return this.http.get(
      `${API_URL}/reports/${id}/pdf`,
      { responseType: 'blob' }
    );
  }
}
