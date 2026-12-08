
import { Component, OnInit, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { marked } from 'marked';
import DOMPurify from 'dompurify';

import {
  ResearchService,
  ResearchResult
} from './services/research.service';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './app.component.html',
  styleUrl: './app.component.scss'
})
export class AppComponent implements OnInit {
  private researchService = inject(ResearchService);

  topic = '';
  loading = false;
  error = '';

  result: ResearchResult | null = null;
  reports: any[] = [];
  renderedReport = '';

  ngOnInit(): void {
    this.loadReports();
  }


loadReports(): void {
  this.researchService.getReports().subscribe({
    next: (response) => {
      this.reports = response.reports;
    },
    error: (error) => {
      console.error('Erreur lors du chargement des rapports:', error);
      this.reports = [];
    }
  });
}


  generateReport(): void {
    if (this.topic.trim().length < 5 || this.loading) {
      return;
    }

    this.loading = true;
    this.error = '';
    this.result = null;
    this.renderedReport = '';

    this.researchService.createResearch(this.topic).subscribe({
      next: async data => {
        this.result = data;

        const html = await marked.parse(data.report);
        this.renderedReport = DOMPurify.sanitize(html);

        this.loading = false;
        this.loadReports();
      },
      error: err => {
        this.error =
          err.error?.detail || 'Research generation failed.';
        this.loading = false;
      }
    });
  }

  openReport(id: string): void {
    this.loading = true;
    this.error = '';

    this.researchService.getReport(id).subscribe({
      next: async data => {
        this.result = data;

        const html = await marked.parse(data.report);
        this.renderedReport = DOMPurify.sanitize(html);

        this.topic = data.topic;
        this.loading = false;
      },
      error: () => {
        this.error = 'Unable to open this report.';
        this.loading = false;
      }
    });
  }

  downloadPdf(): void {
    if (!this.result) return;

    this.researchService
      .downloadPdf(this.result.report_id)
      .subscribe({
        next: blob => {
          const url = window.URL.createObjectURL(blob);
          const link = document.createElement('a');

          link.href = url;
          link.download = 'research-report.pdf';
          link.click();

          window.URL.revokeObjectURL(url);
        },
        error: () => {
          this.error = 'PDF download failed.';
        }
      });
  }
}
