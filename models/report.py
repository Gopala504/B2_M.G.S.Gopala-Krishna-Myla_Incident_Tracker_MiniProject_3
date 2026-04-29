class ReportGenerator:
    def __init__(self, incidents):
        self.incidents = incidents

    def generate_html(self):
        total = len(self.incidents)

        severity_count = {}
        type_count = {}
        team_count = {}

        for i in self.incidents:
            severity_count[i.severity] = severity_count.get(i.severity, 0) + 1

            t = type(i).__name__.replace("Incident", "")
            type_count[t] = type_count.get(t, 0) + 1

            team_count[i.assigned_team] = team_count.get(i.assigned_team, 0) + 1

        type_html = "".join(
            [f'<span class="badge type-badge">{k}: {v}</span>' for k, v in type_count.items()]
        )

        severity_html = "".join(
            [f'<span class="badge {k}">{k}: {v}</span>' for k, v in severity_count.items()]
        )

        team_html = "".join(
            [f'<span class="badge team-badge">{k}: {v}</span>' for k, v in team_count.items()]
        )

        html = f"""
        <html>
        <head>
        <title>Incident Report</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background-color: #f4f6f8;
                padding: 20px;
            }}

            h2 {{
                color: #2c3e50;
            }}

            .card {{
                display: inline-block;
                padding: 15px 20px;
                margin: 10px;
                border-radius: 8px;
                font-weight: bold;
                background-color: #ffffff;
                box-shadow: 0px 2px 5px rgba(0,0,0,0.1);
            }}

            .section {{
                background-color: #ffffff;
                padding: 15px;
                margin-top: 20px;
                border-radius: 8px;
                box-shadow: 0px 2px 5px rgba(0,0,0,0.1);
            }}

            .badge {{
                display: inline-block;
                padding: 8px 12px;
                margin: 6px;
                border-radius: 20px;
                font-weight: bold;
                background-color: #eef2f7;
            }}

            .type-badge {{
                color: #2c3e50;
                border: 1px solid #ccd6e0;
            }}

            .team-badge {{
                color: #34495e;
                border: 1px solid #ccd6e0;
            }}

            .critical {{
                color: red;
                border: 1px solid red;
            }}

            .high {{
                color: orange;
                border: 1px solid orange;
            }}

            .medium {{
                color: goldenrod;
                border: 1px solid goldenrod;
            }}

            .low {{
                color: green;
                border: 1px solid green;
            }}

            table {{
                border-collapse: collapse;
                width: 100%;
                margin-top: 15px;
                background-color: #ffffff;
            }}

            th, td {{
                border: 1px solid #ddd;
                padding: 10px;
                text-align: left;
            }}

            th {{
                background-color: #2c3e50;
                color: white;
            }}
        </style>
        </head>

        <body>
            <h2>IT Incident Auto-Triage Report</h2>

            <div>
                <div class="card">Total: {total}</div>
                <div class="card critical">Critical: {severity_count.get('critical', 0)}</div>
                <div class="card high">High: {severity_count.get('high', 0)}</div>
                <div class="card medium">Medium: {severity_count.get('medium', 0)}</div>
                <div class="card low">Low: {severity_count.get('low', 0)}</div>
            </div>

            <div class="section">
                <h3>Breakdown by Type</h3>
                {type_html}
            </div>

            <div class="section">
                <h3>Breakdown by Severity</h3>
                {severity_html}
            </div>

            <div class="section">
                <h3>Breakdown by Team</h3>
                {team_html}
            </div>

            <div class="section">
                <h3>Incident Details</h3>

                <table>
                    <tr>
                        <th>ID</th>
                        <th>Title</th>
                        <th>Severity</th>
                        <th>Type</th>
                        <th>Team</th>
                        <th>ServiceNow</th>
                        <th>Jira</th>
                        <th>Azure</th>
                    </tr>
        """

        for i in self.incidents:
            html += f"""
                    <tr>
                        <td>{i.id}</td>
                        <td>{i.title}</td>
                        <td class="{i.severity}">{i.severity}</td>
                        <td>{type(i).__name__.replace("Incident", "")}</td>
                        <td>{i.assigned_team}</td>
                        <td>{i.ticket_ids.get('snow')}</td>
                        <td>{i.ticket_ids.get('jira')}</td>
                        <td>{i.ticket_ids.get('azure')}</td>
                    </tr>
            """

        html += """
                </table>
            </div>
        </body>
        </html>
        """

        with open("output/report.html", "w") as f:
            f.write(html)

        print("Final styled report generated!")