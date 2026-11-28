from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Báo cáo kết thúc học phần — Lập trình Python nâng cao")

app.mount("/static", StaticFiles(directory="."), name="static")


@app.get("/", response_class=HTMLResponse)
async def main_page():
    html_content = """<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Báo cáo kết thúc học phần — Lập trình Python nâng cao</title>

  <!-- Google Fonts: Inter & JetBrains Mono -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet" />

  <!-- Tailwind CSS via CDN -->
  <script src="https://cdn.tailwindcss.com"></script>

  <!-- Chart.js via CDN -->
  <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.3/dist/chart.umd.min.js"></script>

  <script>
    tailwind.config = {
      theme: {
        extend: {
          fontFamily: {
            sans: ['Inter', 'system-ui', 'sans-serif'],
            mono: ['JetBrains Mono', 'monospace'],
          },
          colors: {
            navy: '#1e3a8a',
            gold: '#b45309',
          },
        },
      },
    };
  </script>

  <style>
    body {
      font-family: 'Inter', system-ui, sans-serif;
      background-color: #f8fafc;
      color: #0f172a;
      overflow-x: hidden;
    }

    pre, code {
      font-family: 'JetBrains Mono', monospace;
    }

    .doc-card {
      background-color: #ffffff;
      border: 1px solid #e2e8f0;
      box-shadow: 0 4px 16px -4px rgba(30, 58, 138, 0.06);
    }

    .tab-active {
      background-color: #1e3a8a !important;
      color: #ffffff !important;
      border-color: #1e3a8a !important;
      box-shadow: 0 4px 12px -2px rgba(30, 58, 138, 0.3);
    }

    .tab-panel {
      animation: panelFade 0.2s ease-out;
    }

    @keyframes panelFade {
      from { opacity: 0; transform: translateY(4px); }
      to { opacity: 1; transform: translateY(0); }
    }

    input[type="range"] {
      accent-color: #1e3a8a;
    }
  </style>
</head>
<body class="min-h-screen flex flex-col">

  <!-- Thông báo nổi -->
  <div id="toastBanner" class="fixed bottom-5 right-5 z-50 hidden transition-all duration-200 opacity-0 translate-y-2">
    <div class="flex items-center gap-2.5 px-4 py-3 rounded-xl bg-white border-2 border-blue-900 text-slate-900 shadow-lg text-xs sm:text-sm font-semibold">
      <span class="inline-flex h-5 w-5 items-center justify-center rounded-full bg-amber-100 text-amber-800 font-bold">✓</span>
      <span id="toastMessage">Đã cập nhật!</span>
    </div>
  </div>

  <!-- Khung Bìa / Header Trang trọng & Điều hướng Tab theo Mục lục -->
  <header class="bg-white border-b border-slate-200 shadow-sm">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-5 space-y-5">
      <!-- Bìa học thuật -->
      <div class="rounded-2xl bg-gradient-to-br from-slate-50 via-white to-amber-50/50 border-2 border-blue-900/20 p-5 sm:p-7">
        <div class="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-5">
          <div class="space-y-2 min-w-0">
            <!-- Dòng đơn vị + Icon trường học -->
            <div class="flex items-center gap-2 text-xs sm:text-sm font-extrabold tracking-wide uppercase text-blue-900">
              <svg class="w-4 h-4 text-blue-800 shrink-0" viewBox="0 0 24 24" fill="currentColor">
                <path d="M4 10v7h3v-7H4zm6 0v7h3v-7h-3zM2 22h19v-3H2v3zm14-12v7h3v-7h-3zm-4.5-9L2 6v2h19V6l-9.5-5z"/>
              </svg>
              <span>Đại học Đà Nẵng – Trường Đại học Sư phạm – Khoa Toán - Tin</span>
            </div>

            <!-- Badge + Icon tài liệu/báo cáo -->
            <div class="inline-flex items-center gap-1.5 px-3 py-0.5 rounded-md bg-amber-100/90 border border-amber-300 text-amber-900 text-xs font-bold uppercase">
              <svg class="w-3.5 h-3.5 text-amber-800 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
                <polyline points="14 2 14 8 20 8"/>
                <line x1="16" y1="13" x2="8" y2="13"/>
                <line x1="16" y1="17" x2="8" y2="17"/>
              </svg>
              <span>Báo cáo kết thúc học phần: Tiểu luận</span>
            </div>

            <!-- Tiêu đề chính + Icon mã nguồn/biểu đồ -->
            <h1 class="flex items-center gap-2.5 text-2xl sm:text-3xl font-black text-blue-950 tracking-tight uppercase pt-1">
              <svg class="w-7 h-7 sm:w-8 sm:h-8 text-blue-900 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
                <polyline points="16 18 22 12 16 6"/>
                <polyline points="8 6 2 12 8 18"/>
              </svg>
              <span>Học phần: Lập trình Python nâng cao</span>
            </h1>

            <!-- Metadata + Icon từng mục -->
            <div class="flex flex-wrap gap-x-6 gap-y-2 text-xs sm:text-sm text-slate-700 pt-1">
              <span class="inline-flex items-center gap-1.5">
                <svg class="w-4 h-4 text-blue-800 shrink-0" viewBox="0 0 24 24" fill="currentColor">
                  <path d="M12 12c2.7 0 4.8-2.1 4.8-4.8S14.7 2.4 12 2.4 7.2 4.5 7.2 7.2 9.3 12 12 12zm0 2.4c-3.2 0-9.6 1.6-9.6 4.8v2.4h19.2v-2.4c0-3.2-6.4-4.8-9.6-4.8z"/>
                </svg>
                <span><strong class="text-blue-900">Giảng viên hướng dẫn:</strong> TS. Phan Trần Đức Minh</span>
              </span>

              <span class="inline-flex items-center gap-1.5">
                <svg class="w-4 h-4 text-amber-700 shrink-0" viewBox="0 0 24 24" fill="currentColor">
                  <path d="M16 11c1.66 0 2.99-1.34 2.99-3S17.66 5 16 5c-1.66 0-3 1.34-3 3s1.34 3 3 3zm-8 0c1.66 0 2.99-1.34 2.99-3S9.66 5 8 5C6.34 5 5 6.34 5 8s1.34 3 3 3zm0 2c-2.33 0-7 1.17-7 3.5V19h14v-2.5c0-2.33-4.67-3.5-7-3.5zm8 0c-.29 0-.62.02-.97.05 1.16.84 1.97 1.97 1.97 3.45V19h6v-2.5c0-2.33-4.67-3.5-7-3.5z"/>
                </svg>
                <span><strong class="text-amber-800">Nhóm học phần:</strong> 25-0201</span>
              </span>

              <span class="inline-flex items-center gap-1.5">
                <svg class="w-4 h-4 text-slate-600 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <rect x="3" y="4" width="18" height="18" rx="2" ry="2"/>
                  <line x1="16" y1="2" x2="16" y2="6"/>
                  <line x1="8" y1="2" x2="8" y2="6"/>
                  <line x1="3" y1="10" x2="21" y2="10"/>
                </svg>
                <span><strong class="text-slate-800">Ngày:</strong> 30/11/2026</span>
              </span>
            </div>
          </div>

          <!-- Khung Sinh viên thực hiện bên phải -->
          <div class="lg:text-right bg-white/95 rounded-2xl border border-amber-300/80 p-4 lg:p-5 shrink-0 shadow-xs space-y-1">
            <div class="inline-flex items-center lg:justify-end gap-1.5 text-[11px] font-bold uppercase tracking-wider text-amber-800">
              <svg class="w-3.5 h-3.5 text-amber-700 shrink-0" viewBox="0 0 24 24" fill="currentColor">
                <path d="M12 3 1 9l4 2.18v6L12 21l7-3.82v-6l2-1.09V17h2V9L12 3zm6.82 6L12 12.72 5.18 9 12 5.28 18.82 9zM17 15.99l-5 2.73-5-2.73v-3.72L12 15l5-2.73v3.72z"/>
              </svg>
              <span>Sinh viên thực hiện</span>
            </div>

            <div class="text-lg sm:text-xl font-extrabold text-blue-950">Nguyễn Thị Thanh Trúc</div>

            <div class="inline-flex items-center lg:justify-end gap-1.5 text-xs sm:text-sm font-semibold text-blue-900">
              <svg class="w-3.5 h-3.5 text-blue-800 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <ellipse cx="12" cy="5" rx="9" ry="3"/>
                <path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"/>
                <path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"/>
              </svg>
              <span>Lớp 25CKDL – Khoa học dữ liệu</span>
            </div>

            <div class="inline-flex items-center lg:justify-end gap-1.5 text-xs text-slate-600">
              <svg class="w-3.5 h-3.5 text-slate-500 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/>
                <circle cx="12" cy="7" r="4"/>
              </svg>
              <span>Ngày sinh: <strong>11/04/2007</strong></span>
            </div>
          </div>
        </div>
      </div>

      <!-- Thanh Tab theo Mục lục -->
      <nav aria-label="Mục lục tiểu luận" class="flex items-center gap-2 overflow-x-auto pb-1">
        <button data-tab="preface" class="tab-btn tab-active shrink-0 inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs sm:text-sm font-bold bg-slate-100 text-slate-700 border border-slate-200 hover:bg-blue-50 transition cursor-pointer">
          <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>
          <span>Lời nói đầu</span>
        </button>
        <button data-tab="ch1" class="tab-btn shrink-0 inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs sm:text-sm font-bold bg-slate-100 text-slate-700 border border-slate-200 hover:bg-blue-50 transition cursor-pointer">
          <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="12" cy="12" r="10"/><line x1="12" y1="16" x2="12" y2="12"/><line x1="12" y1="8" x2="12.01" y2="8"/></svg>
          <span>1. Giới thiệu chung</span>
        </button>
        <button data-tab="ch2" class="tab-btn shrink-0 inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs sm:text-sm font-bold bg-slate-100 text-slate-700 border border-slate-200 hover:bg-blue-50 transition cursor-pointer">
          <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><line x1="8.59" y1="13.51" x2="15.42" y2="17.49"/><line x1="15.41" y1="6.51" x2="8.59" y2="10.49"/></svg>
          <span>2. Mô phỏng chuyển động Brown</span>
        </button>
        <button data-tab="ch3" class="tab-btn shrink-0 inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs sm:text-sm font-bold bg-slate-100 text-slate-700 border border-slate-200 hover:bg-blue-50 transition cursor-pointer">
          <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>
          <span>3. Bảng điều khiển cổ phiếu</span>
        </button>
        <button data-tab="ch4" class="tab-btn shrink-0 inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs sm:text-sm font-bold bg-slate-100 text-slate-700 border border-slate-200 hover:bg-blue-50 transition cursor-pointer">
          <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M22 12h-4l-3 9L9 3l-3 9H2"/></svg>
          <span>4. Hồi quy dự đoán sức khỏe</span>
        </button>
        <button data-tab="ch5" class="tab-btn shrink-0 inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs sm:text-sm font-bold bg-slate-100 text-slate-700 border border-slate-200 hover:bg-blue-50 transition cursor-pointer">
          <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><polyline points="23 6 13.5 15.5 8.5 10.5 1 18"/><polyline points="17 6 23 6 23 12"/></svg>
          <span>5. Kinh tế vĩ mô Việt Nam</span>
        </button>
        <button data-tab="conclusion" class="tab-btn shrink-0 inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs sm:text-sm font-bold bg-slate-100 text-slate-700 border border-slate-200 hover:bg-blue-50 transition cursor-pointer">
          <svg class="w-3.5 h-3.5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>
          <span>Kết luận &amp; Tài liệu tham khảo</span>
        </button>
      </nav>
    </div>
  </header>

  <!-- Nội dung chính -->
  <main class="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 lg:px-8 py-6 sm:py-8 space-y-6">

    <!-- ===================================================================== -->
    <!-- TAB: LỜI NÓI ĐẦU                                                     -->
    <!-- ===================================================================== -->
    <section id="panel-preface" class="tab-panel space-y-6">
      <div class="doc-card rounded-2xl p-6 sm:p-8 border-t-4 border-t-blue-900 space-y-5">
        <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-100 pb-3">
          <h2 class="text-xl sm:text-2xl font-black text-blue-950 uppercase">Lời nói đầu</h2>
          <span class="text-xs font-bold px-3 py-1 rounded-full bg-amber-100 text-amber-900 border border-amber-200">
            Mở đầu • 30/11/2026
          </span>
        </div>

        <p class="text-sm sm:text-base text-slate-700 leading-relaxed text-justify">
          Trong kỷ nguyên chuyển đổi số và bùng nổ dữ liệu lớn hiện nay, lập trình không còn đơn thuần là việc viết nên những dòng mã thực thi các tác vụ rời rạc, mà đã trở thành công cụ cốt lõi để mô hình hóa thế giới thực, khai phá tri thức từ dữ liệu và hỗ trợ đưa ra quyết định chiến lược. Với hệ sinh thái thư viện phong phú, cú pháp tinh gọn cùng khả năng tính toán khoa học mạnh mẽ, ngôn ngữ lập trình Python đã khẳng định vị thế dẫn đầu trong các lĩnh vực từ mô phỏng vật lý, phân tích tài chính định lượng, học máy cho đến kinh tế lượng. Tuy nhiên, để chuyển hóa từ việc nắm vững cú pháp cơ bản sang khả năng giải quyết trọn vẹn các bài toán thực tiễn đa chiều đòi hỏi người học phải có tư duy hệ thống, biết cách phối hợp nhịp nhàng giữa các công cụ tính toán số học, xử lý dữ liệu và trực quan hóa tương tác. Xuất phát từ tính cấp thiết đó, việc thực hiện tiểu luận tổng hợp cho học phần <strong>Lập trình Python nâng cao</strong> là một bước đệm quan trọng nhằm hệ thống hóa kiến thức chuyên sâu và rèn luyện kỹ năng giải quyết vấn đề toàn diện trong khoa học dữ liệu.
        </p>

        <div class="rounded-2xl bg-slate-50 border border-slate-200 p-5 space-y-3">
          <h3 class="text-sm sm:text-base font-extrabold text-blue-950">Mục tiêu trọng tâm của quyển tiểu luận</h3>
          <ul class="space-y-2 text-sm text-slate-700 list-disc pl-5">
            <li><strong>Về mô phỏng khoa học:</strong> Ứng dụng tính toán mảng đa chiều của <code class="text-xs bg-white px-1.5 py-0.5 rounded border">NumPy</code> để mô phỏng chuyển động Brown và bước ngẫu nhiên của các hạt bụi trong không gian giới hạn, kết hợp kỹ thuật hoạt họa để trực quan hóa quy luật vật lý ngẫu nhiên.</li>
            <li><strong>Về phân tích tài chính tương tác:</strong> Thiết kế bảng điều khiển đa chức năng thông qua <code class="text-xs bg-white px-1.5 py-0.5 rounded border">IPyWidgets</code>, cho phép lọc dữ liệu động, truy xuất bảng số liệu và theo dõi trực quan biến động giá cổ phiếu theo thời gian thực.</li>
            <li><strong>Về học máy dự đoán:</strong> Khai thác thư viện <code class="text-xs bg-white px-1.5 py-0.5 rounded border">Scikit-learn</code> để xây dựng các mô hình hồi quy tuyến tính đơn biến và đa biến đánh giá mối tương quan giữa chỉ số khối cơ thể (BMI), độ tuổi và nồng độ cholesterol, đồng thời tích hợp giao diện tương tác hỗ trợ chẩn đoán sơ bộ các chỉ số sức khỏe.</li>
            <li><strong>Về phân tích dữ liệu vĩ mô:</strong> Sử dụng thư viện <code class="text-xs bg-white px-1.5 py-0.5 rounded border">Seaborn</code> để trực quan hóa và luận giải mối quan hệ kinh tế giữa tỷ lệ lạm phát và tốc độ tăng trưởng GDP của Việt Nam qua các giai đoạn lịch sử.</li>
          </ul>
        </div>

        <p class="text-sm sm:text-base text-slate-700 leading-relaxed text-justify">
          Trong suốt quá trình học tập, nghiên cứu và hoàn thiện quyển tiểu luận này, em đã nhận được sự dìu dắt tận tình cùng những định hướng chuyên môn sâu sắc từ <strong>Thầy Phan Trần Đức Minh</strong> — giảng viên trực tiếp giảng dạy học phần Lập trình Python nâng cao. Những bài giảng tâm huyết, sự khắt khe trong chuẩn mực kỹ thuật và tư duy tiếp cận vấn đề mà Thầy truyền đạt không chỉ giúp em tháo gỡ nhiều vướng mắc trong quá trình lập trình và trình bày báo cáo khoa học, mà còn khơi dậy niềm đam mê nghiên cứu chuyên sâu lĩnh vực Khoa học dữ liệu. Em xin bày tỏ lòng biết ơn đến quý Thầy Cô <strong>Khoa Toán - Tin, Trường Đại học Sư phạm - Đại học Đà Nẵng</strong> đã luôn tạo điều kiện thuận lợi về môi trường học thuật và tài nguyên để em có thể hoàn thành tốt học phần này.
        </p>

        <p class="text-sm sm:text-base text-slate-700 leading-relaxed text-justify">
          Mặc dù đã dành nhiều tâm huyết và nỗ lực kiểm thử kỹ lưỡng từ khâu xử lý mã nguồn đến trình bày văn bản khoa học, song do giới hạn về mặt kinh nghiệm thực tiễn, bài tiểu luận chắc chắn không thể tránh khỏi những thiếu sót nhất định. Em rất mong nhận được những ý kiến nhận xét, đóng góp quý báu từ Thầy để em có thể hoàn thiện hơn nữa về kiến thức và kỹ năng của bản thân trong chặng đường học tập sắp tới. Xin chân thành cảm ơn!
        </p>

        <div class="pt-2 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-2 text-xs sm:text-sm text-slate-600 border-t border-slate-100">
          <span>Sinh viên: <strong>Nguyễn Thị Thanh Trúc</strong> (11/04/2007 • Lớp 25CKDL)</span>
          <span class="font-semibold text-blue-900">Đà Nẵng, Ngày 30 Tháng 11 Năm 2026</span>
        </div>
      </div>
    </section>

    <!-- ===================================================================== -->
    <!-- TAB: 1. GIỚI THIỆU CHUNG                                             -->
    <!-- ===================================================================== -->
    <section id="panel-ch1" class="tab-panel hidden space-y-6">
      <div class="doc-card rounded-2xl p-6 sm:p-8 border-t-4 border-t-blue-900 space-y-5">
        <h2 class="text-xl sm:text-2xl font-black text-blue-950">1. Giới thiệu chung</h2>

        <div class="space-y-2">
          <h3 class="text-base sm:text-lg font-extrabold text-blue-900">1.1. Tổng quan về đề tài và các bài toán cốt lõi</h3>
          <p class="text-sm text-slate-700 leading-relaxed">
            Trong bối cảnh khoa học công nghệ và phân tích dữ liệu phát triển mạnh mẽ, ngôn ngữ lập trình Python trở thành công cụ đắc lực nhờ tính linh hoạt, cú pháp tối ưu và hệ sinh thái thư viện phong phú. Tiểu luận kết thúc học phần Lập trình Python nâng cao tổng hợp các bài toán tiêu biểu:
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4 pt-2">
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200">
              <div class="font-bold text-blue-950">• Mô phỏng vật lý</div>
              <p class="text-xs sm:text-sm text-slate-700 mt-1">Mô phỏng chuyển động Brown của các hạt bụi trong hộp kín, kết hợp bước ngẫu nhiên (Random Walk), điều kiện biên va chạm thành hộp và hoạt họa (Animation) xuất video trực quan.</p>
            </div>
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200">
              <div class="font-bold text-blue-950">• Xây dựng bảng điều khiển tài chính</div>
              <p class="text-xs sm:text-sm text-slate-700 mt-1">Thiết kế Dashboard tương tác phân tích biến động giá cổ phiếu dựa trên tệp lịch sử <code class="text-xs bg-white px-1 rounded border">abc-36.csv</code> (365 ngày × 7 cột).</p>
            </div>
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200">
              <div class="font-bold text-blue-950">• Mô hình học máy dự đoán sức khỏe</div>
              <p class="text-xs sm:text-sm text-slate-700 mt-1">Huấn luyện mô hình hồi quy tuyến tính đơn biến và đa biến từ <code class="text-xs bg-white px-1 rounded border">health.csv</code> (age, bmi, chol) kèm giao diện widget tính BMI và phỏng đoán cholesterol.</p>
            </div>
            <div class="p-4 rounded-xl bg-slate-50 border border-slate-200">
              <div class="font-bold text-blue-950">• Trực quan hóa dữ liệu kinh tế vĩ mô</div>
              <p class="text-xs sm:text-sm text-slate-700 mt-1">Xây dựng biểu đồ phân tích mối quan hệ giữa tốc độ tăng trưởng GDP và tỷ lệ lạm phát Việt Nam qua các giai đoạn lịch sử.</p>
            </div>
          </div>
        </div>

        <div class="space-y-2 pt-2">
          <h3 class="text-base sm:text-lg font-extrabold text-blue-900">1.2. Các công cụ và thư viện Python cốt lõi</h3>
          <ul class="space-y-2 text-sm text-slate-700 list-disc pl-5">
            <li><strong>NumPy:</strong> Tính toán số học hiệu năng cao, mảng đa chiều và mô phỏng hiện tượng vật lý ngẫu nhiên.</li>
            <li><strong>Pandas:</strong> Đọc, làm sạch, tiền xử lý và cấu trúc hóa dữ liệu dạng bảng (<code class="text-xs bg-slate-100 px-1 rounded">.csv</code>).</li>
            <li><strong>Scikit-learn:</strong> Thư viện học máy cung cấp các mô hình hồi quy tuyến tính và công cụ đánh giá thống kê.</li>
            <li><strong>IPyWidgets:</strong> Xây dựng các thành phần giao diện điều khiển tương tác trong môi trường Notebook/Python.</li>
            <li><strong>Seaborn &amp; Matplotlib:</strong> Trực quan hóa dữ liệu qua biểu đồ thống kê, đồ thị đường, biểu đồ phân tán và hoạt họa.</li>
          </ul>
        </div>

        <div class="space-y-2 pt-2">
          <h3 class="text-base sm:text-lg font-extrabold text-blue-900">1.3. Cấu trúc giải quyết vấn đề</h3>
          <p class="text-sm text-slate-700 leading-relaxed">
            Báo cáo được tổ chức xuyên suốt từ nền tảng lý thuyết và mô phỏng vật lý (Mục 2), bảng điều khiển cổ phiếu (Mục 3), mô hình hồi quy tuyến tính sức khỏe (Mục 4), phân tích kinh tế vĩ mô Việt Nam (Mục 5) đến phần Kết luận &amp; Tài liệu tham khảo.
          </p>
        </div>
      </div>
    </section>

<!-- ===================================================================== -->
    <!-- TAB 2: CHUYỂN ĐỘNG BROWN 3D (CHƯƠNG 2 - NỘI DUNG 1)                   -->
    <!-- ===================================================================== -->
    <section id="panel-brownian" class="tab-panel hidden space-y-8">
      <!-- Theory Card -->
      <div class="glass-card rounded-2xl p-6 sm:p-8 space-y-5">
        <div class="flex flex-wrap items-center justify-between gap-2">
          <div>
            <span class="inline-block px-3 py-1 rounded-full text-xs font-semibold bg-sky-500/15 text-sky-300 border border-sky-400/30">
              Chương 2 — Nội dung 1
            </span>
            <h2 class="text-2xl font-bold text-white mt-2">
              2.1. Cơ sở lý thuyết: Bước ngẫu nhiên &amp; Chuyển động Brown
            </h2>
          </div>
          <span class="text-xs px-3 py-1.5 rounded-xl bg-slate-900 border border-slate-700 text-slate-300 font-mono">
            Video: brownian.mp4 (30s, 25fps) • Ảnh: brownian.png
          </span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-6 text-sm text-slate-300 leading-relaxed">
          <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 space-y-2">
            <h3 class="font-bold text-white text-base">Bước ngẫu nhiên (Random Walk)</h3>
            <p>
              Là quá trình chuyển động rời rạc qua từng bước thời gian <code class="text-sky-300">Δt</code> mà hướng và biên độ mỗi bước tuân theo quy luật ngẫu nhiên. Vị trí tại bước thứ <code class="text-sky-300">n</code> được tích lũy từ trạng thái ban đầu:
            </p>
            <div class="p-3 rounded-lg bg-slate-950 border border-slate-800 font-mono text-sky-300 text-center text-xs sm:text-sm">
              r_n = r_0 + Σ_{k=1}^{n} Δr_k
            </div>
            <p>
              Khi bước nhảy nhỏ và số bước đủ lớn, quá trình rời rạc hội tụ về mô hình khuếch tán liên tục trong vật lý và xác suất thống kê.
            </p>
          </div>

          <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 space-y-2">
            <h3 class="font-bold text-white text-base">Chuyển động Brown trong không gian 3D</h3>
            <p>
              Mô tả chuyển động nhiệt hỗn loạn, liên tục đổi hướng của các hạt vi mô do va chạm ngẫu nhiên với các phân tử môi trường. Trong không gian 3 chiều (<code class="text-sky-300">d = 3</code>), bình phương độ dịch chuyển trung bình (<strong>MSD</strong>) tăng tuyến tính theo thời gian:
            </p>
            <div class="p-3 rounded-lg bg-slate-950 border border-slate-800 font-mono text-emerald-300 text-center text-xs sm:text-sm">
              &lt;||r(t) - r(0)||²&gt; = 6Dt
            </div>
            <p>
              trong đó <code class="text-sky-300">D</code> là hệ số khuếch tán của hạt trong môi trường và các số gia dịch chuyển độc lập theo phân phối chuẩn kỳ vọng 0.
            </p>
          </div>
        </div>
      </div>

      <!-- Interactive Browser Canvas Simulation -->
      <div class="glass-card rounded-2xl p-6 space-y-5">
        <div class="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
          <div>
            <h3 class="text-xl font-bold text-white">Mô phỏng tương tác trực tiếp trên trình duyệt (3D + 3 mặt chiếu xy, xz, yz)</h3>
            <p class="text-xs sm:text-sm text-slate-400 mt-0.5">
              Mô phỏng phản xạ đàn hồi bên trong hộp lập phương <code class="text-sky-300">[0, 6]³</code> với bán kính hạt <code class="text-sky-300">r = 0.2</code>, 3 nhóm màu Đỏ (X) – Xanh lá (Y) – Tím (Z).
            </p>
          </div>

          <div class="flex flex-wrap items-center gap-2">
            <button id="btnToggleBrownian" class="px-4 py-2 rounded-xl bg-sky-500 hover:bg-sky-400 text-slate-950 font-bold text-sm transition cursor-pointer">
              Tạm dừng
            </button>
            <button id="btnResetBrownian" class="px-4 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-white font-semibold text-sm border border-slate-700 transition cursor-pointer">
              Đặt lại
            </button>
          </div>
        </div>

        <!-- Sliders -->
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-800 text-xs sm:text-sm">
          <div>
            <div class="flex justify-between mb-1">
              <label for="sliderParticles" class="text-slate-300 font-medium">Số hạt mô phỏng:</label>
              <span id="valParticles" class="font-mono font-bold text-sky-300">300</span>
            </div>
            <input id="sliderParticles" type="range" min="60" max="450" step="30" value="300" class="w-full cursor-pointer" />
          </div>

          <div>
            <div class="flex justify-between mb-1">
              <label for="sliderStepSize" class="text-slate-300 font-medium">Độ lệch chuẩn bước nhảy:</label>
              <span id="valStepSize" class="font-mono font-bold text-emerald-300">0.040</span>
            </div>
            <input id="sliderStepSize" type="range" min="0.015" max="0.09" step="0.005" value="0.04" class="w-full cursor-pointer" />
          </div>

          <div>
            <div class="flex justify-between mb-1">
              <label for="sliderTrail" class="text-slate-300 font-medium">Độ dài vệt quỹ đạo:</label>
              <span id="valTrail" class="font-mono font-bold text-purple-300">25</span>
            </div>
            <input id="sliderTrail" type="range" min="5" max="60" step="5" value="25" class="w-full cursor-pointer" />
          </div>
        </div>

        <!-- Responsive Canvas Container -->
        <div class="w-full rounded-2xl overflow-hidden border border-slate-700/90 bg-[#13131f]">
          <canvas id="brownianCanvas" class="w-full block"></canvas>
        </div>

        <!-- Output Artifacts Notice -->
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs sm:text-sm">
          <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 flex items-start gap-3">
            <span class="px-2.5 py-1 rounded-lg bg-indigo-500/20 text-indigo-300 font-mono font-bold shrink-0">.MP4</span>
            <div>
              <strong class="text-white">Tệp video xuất ra: <code class="text-sky-300">brownian.mp4</code></strong>
              <p class="text-slate-400 mt-0.5">
                Thời lượng 30 giây, tốc độ 25 khung hình/giây (750 khung hình), tích hợp truy vết quỹ đạo 3 hạt đại diện, cập nhật tọa độ động và góc nhìn 3D xoay trọn 360°.
              </p>
            </div>
          </div>

          <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 flex items-start gap-3">
            <span class="px-2.5 py-1 rounded-lg bg-emerald-500/20 text-emerald-300 font-mono font-bold shrink-0">.PNG</span>
            <div>
              <strong class="text-white">Ảnh trạng thái kết thúc: <code class="text-emerald-300">brownian.png</code></strong>
              <p class="text-slate-400 mt-0.5">
                Ghi nhận trạng thái phân bố hạt tại khung hình cuối cùng cùng tọa độ 3 hạt đại diện để chèn trực tiếp vào báo cáo tiểu luận.
              </p>
            </div>
          </div>
        </div>
      </div>

      <!-- 4-Part Method & Python Code Breakdown -->
      <div class="glass-card rounded-2xl p-6 sm:p-8 space-y-6">
        <div class="flex flex-wrap items-center justify-between gap-3">
          <h3 class="text-xl font-bold text-white">2.2. Phương pháp và cài đặt (Chia 4 mục chi tiết)</h3>
          <button onclick="copyCode('pythonBrownianCode')" class="px-3.5 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-sky-300 border border-slate-700 text-xs font-semibold transition cursor-pointer">
            Sao chép toàn bộ mã Python
          </button>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm text-slate-300">
          <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 space-y-1.5">
            <h4 class="font-bold text-sky-300">Mục 1: Khởi tạo tham số &amp; điều kiện biên phản xạ</h4>
            <p>
              Thiết lập 300 hạt (<code class="text-slate-200">n_particles = 300</code>) trong hộp lập phương <code class="text-slate-200">[0, 6]³</code> (<code class="text-slate-200">box_size = 6.0</code>) kéo dài 30 giây ở 25 fps (<code class="text-slate-200">n_steps = 750</code>). Mỗi bước, ma trận <code class="text-slate-200">positions</code> (300 × 3) cộng thêm bước ngẫu nhiên chuẩn <code class="text-slate-200">np.random.normal(0, step_size, ...)</code>. Vì bán kính hạt <code class="text-slate-200">r = 0.2</code>, tâm hạt nằm trong <code class="text-slate-200">[0.2, 5.8]</code>: chạm biên dưới (<code class="text-slate-200">pos - r &lt; 0</code>) phản xạ thành <code class="text-slate-200">2*r - pos</code>; chạm biên trên (<code class="text-slate-200">pos + r &gt; box_size</code>) phản xạ thành <code class="text-slate-200">2*box_size - 2*r - pos</code>. Chia 3 nhóm màu Đỏ (X), Xanh lá (Y), Tím (Z).
            </p>
          </div>

          <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 space-y-1.5">
            <h4 class="font-bold text-indigo-300">Mục 2: Thiết kế khung giao diện 3D + 3 mặt chiếu</h4>
            <p>
              Hàm <code class="text-slate-200">create_figure()</code> sử dụng <code class="text-slate-200">GridSpec</code> (3 hàng × 2 cột): cột trái hiển thị không gian 3D (<code class="text-slate-200">ax3d</code>), cột phải hiển thị lần lượt 3 mặt phẳng chiếu <strong>xy</strong>, <strong>xz</strong> và <strong>yz</strong> với nền tối khoa học đồng nhất cho cả video lẫn ảnh tĩnh.
            </p>
          </div>

          <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 space-y-1.5">
            <h4 class="font-bold text-purple-300">Mục 3: Truy vết quỹ đạo &amp; xoay camera xuất brownian.mp4</h4>
            <p>
              Vẽ vệt quỹ đạo (<code class="text-slate-200">trail_len = 25</code>) cho 3 hạt đại diện, cập nhật tọa độ động trên trục, hiệu ứng độ trong suốt <code class="text-slate-200">alpha</code>, xoay góc <code class="text-slate-200">azim</code> trọn 360° qua 750 khung hình và xuất <code class="text-slate-200">brownian.mp4</code> bằng <code class="text-slate-200">FuncAnimation</code> + <code class="text-slate-200">FFMpegWriter</code>.
            </p>
          </div>

          <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 space-y-1.5">
            <h4 class="font-bold text-emerald-300">Mục 4: Xuất ảnh trạng thái kết thúc brownian.png</h4>
            <p>
              Lấy cấu hình tọa độ tại bước cuối <code class="text-slate-200">history[-1]</code> để xuất tệp hình ảnh <code class="text-slate-200">brownian.png</code> (150 dpi) phục vụ chèn trực tiếp vào tài liệu báo cáo.
            </p>
          </div>
        </div>

        <div class="rounded-xl bg-slate-950 border border-slate-800 overflow-hidden">
          <div class="px-4 py-2 bg-slate-900 border-b border-slate-800 text-xs font-mono text-slate-400">
            brownian_3d_simulation.py
          </div>
          <pre class="p-4 overflow-x-auto"><code id="pythonBrownianCode">import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation, FFMpegWriter

# [Mục 1] Cấu hình tham số (30 giây với 25 fps -> 750 frames) &amp; điều kiện biên [0, 6]^3
np.random.seed(42)
n_particles = 300
n_steps = 750
box_size = 6.0
step_size = 0.04
particle_radius = 0.2

positions = np.random.uniform(particle_radius + 1, box_size - particle_radius - 1, (n_particles, 3))
history = np.zeros((n_steps, n_particles, 3))
history[0] = positions.copy()

for t in range(1, n_steps):
    positions += np.random.normal(0, step_size, (n_particles, 3))
    for i in range(n_particles):
        for d in range(3):
            if positions[i, d] - particle_radius &lt; 0:
                positions[i, d] = particle_radius * 2 - positions[i, d]
            elif positions[i, d] + particle_radius &gt; box_size:
                positions[i, d] = 2 * box_size - 2 * particle_radius - positions[i, d]
    history[t] = positions.copy()

# Phân chia 3 nhóm màu chủ đạo: Đỏ (X), Xanh lá (Y), Tím (Z)
group_size = n_particles // 3
base_colors = np.zeros((n_particles, 4))
base_colors[:group_size, :] = [0.9, 0.2, 0.2, 1.0]
base_colors[group_size:2*group_size, :] = [0.1, 0.8, 0.3, 1.0]
base_colors[2*group_size:, :] = [0.6, 0.2, 0.9, 1.0]

# [Mục 2] Thiết kế khung giao diện 3D + 3 mặt chiếu xy, xz, yz
def create_figure():
    fig = plt.figure(figsize=(11, 7), facecolor='#11111b')
    gs = fig.add_gridspec(3, 2, width_ratios=[1.3, 1], wspace=0.3, hspace=0.35)
    ax3d = fig.add_subplot(gs[:, 0], projection='3d', facecolor='#1e1e2e')
    axs = [
        ax3d,
        fig.add_subplot(gs[0, 1], facecolor='#1e1e2e'),
        fig.add_subplot(gs[1, 1], facecolor='#1e1e2e'),
        fig.add_subplot(gs[2, 1], facecolor='#1e1e2e'),
    ]
    for ax in axs:
        ax.set_facecolor('#1e1e2e')
        for spine in ax.spines.values():
            spine.set_color('#cdd6f4')
    ax3d.set_xlim(0, box_size)
    ax3d.set_ylim(0, box_size)
    ax3d.set_zlim(0, box_size)
    ax3d.set_xlabel('x = 0.00', color='#ff6b6b', labelpad=2, fontsize=9)
    ax3d.set_ylabel('y = 0.00', color='#51cf66', labelpad=2, fontsize=9)
    ax3d.set_zlabel('z = 0.00', color='#cc5de8', labelpad=2, fontsize=9)
    ax3d.tick_params(colors='#cdd6f4', labelsize=8)
    for ax, title in zip(axs[1:], ['Mặt phẳng xy', 'Mặt phẳng xz', 'Mặt phẳng yz']):
        ax.set_xlim(0, box_size)
        ax.set_ylim(0, box_size)
        ax.set_title(title, color='#cdd6f4', fontsize=9, pad=2)
        ax.tick_params(colors='#cdd6f4', labelsize=7)
    return fig, axs

# [Mục 3] Truy vết quỹ đạo, xoay camera động và xuất video brownian.mp4
fig_v, axs_v = create_figure()
initial_p = history[0]
alphas = 0.3 + 0.7 * (1.0 - np.abs(initial_p[:, 0] - box_size / 2) / (box_size / 2))
current_colors = base_colors.copy()
current_colors[:, 3] = np.clip(alphas, 0.15, 1.0)

scat3d = axs_v[0].scatter(initial_p[:, 0], initial_p[:, 1], initial_p[:, 2], s=30, c=current_colors, edgecolors='none')
scats_2d = [
    axs_v[i].scatter(initial_p[:, d1], initial_p[:, d2], s=15, c=current_colors, edgecolors='none')
    for i, (d1, d2) in enumerate([(0, 1), (0, 2), (1, 2)], 1)
]

idx_1, idx_2, idx_3 = 0, group_size, 2 * group_size
trail_len = 25
line_trail1, = axs_v[0].plot([], [], [], color='#ff6b6b', lw=2, alpha=0.8)
line_trail2, = axs_v[0].plot([], [], [], color='#51cf66', lw=2, alpha=0.8)
line_trail3, = axs_v[0].plot([], [], [], color='#cc5de8', lw=2, alpha=0.8)

coord_text = axs_v[0].text2D(
    0.02, 0.90, "", transform=axs_v[0].transAxes, color='#cdd6f4', fontsize=8, fontweight='bold',
    bbox=dict(boxstyle='round,pad=0.4', facecolor='#313244', edgecolor='#45475a', alpha=0.85)
)

def update(frame):
    p = history[frame]
    axs_v[0].set_xlabel(f'x = {p[0, 0]:.2f}', color='#ff6b6b', labelpad=2, fontsize=9)
    axs_v[0].set_ylabel(f'y = {p[0, 1]:.2f}', color='#51cf66', labelpad=2, fontsize=9)
    axs_v[0].set_zlabel(f'z = {p[0, 2]:.2f}', color='#cc5de8', labelpad=2, fontsize=9)
    axs_v[0].view_init(elev=30, azim=30 + frame * (360 / n_steps))
    dynamic_alphas = 0.3 + 0.7 * (1.0 - np.abs(p[:, 0] - box_size / 2) / (box_size / 2))
    dynamic_colors = base_colors.copy()
    dynamic_colors[:, 3] = np.clip(dynamic_alphas, 0.15, 1.0)
    scat3d._offsets3d = (p[:, 0], p[:, 1], p[:, 2])
    scat3d.set_facecolor(dynamic_colors)
    for s_2d, (d1, d2) in zip(scats_2d, [(0, 1), (0, 2), (1, 2)]):
        s_2d.set_offsets(p[:, [d1, d2]])
        s_2d.set_facecolor(dynamic_colors)
    start_f = max(0, frame - trail_len)
    t_hist = history[start_f:frame + 1]
    line_trail1.set_data(t_hist[:, idx_1, 0], t_hist[:, idx_1, 1])
    line_trail1.set_3d_properties(t_hist[:, idx_1, 2])
    line_trail2.set_data(t_hist[:, idx_2, 0], t_hist[:, idx_2, 1])
    line_trail2.set_3d_properties(t_hist[:, idx_2, 2])
    line_trail3.set_data(t_hist[:, idx_3, 0], t_hist[:, idx_3, 1])
    line_trail3.set_3d_properties(t_hist[:, idx_3, 2])
    coord_text.set_text(
        f"Frame: {frame}/{n_steps}\n"
        f"• Hạt 1 (Đỏ): ({p[idx_1,0]:.2f}, {p[idx_1,1]:.2f}, {p[idx_1,2]:.2f})\n"
        f"• Hạt 2 (Xanh): ({p[idx_2,0]:.2f}, {p[idx_2,1]:.2f}, {p[idx_2,2]:.2f})\n"
        f"• Hạt 3 (Tím): ({p[idx_3,0]:.2f}, {p[idx_3,1]:.2f}, {p[idx_3,2]:.2f})"
    )
    return [scat3d] + scats_2d + [line_trail1, line_trail2, line_trail3, coord_text]

anim = FuncAnimation(fig_v, update, frames=n_steps, interval=40)
anim.save("brownian.mp4", writer=FFMpegWriter(fps=25, bitrate=2500))
plt.close(fig_v)

# [Mục 4] Xuất ảnh trạng thái kết thúc brownian.png
fig_f, axs_f = create_figure()
fp = history[-1]
final_alphas = 0.3 + 0.7 * (1.0 - np.abs(fp[:, 0] - box_size / 2) / (box_size / 2))
final_colors = base_colors.copy()
final_colors[:, 3] = np.clip(final_alphas, 0.15, 1.0)
axs_f[0].scatter(fp[:, 0], fp[:, 1], fp[:, 2], s=30, c=final_colors, edgecolors='none')
for i, (d1, d2) in enumerate([(0, 1), (0, 2), (1, 2)], 1):
    axs_f[i].scatter(fp[:, d1], fp[:, d2], s=15, c=final_colors, edgecolors='none')
fig_f.suptitle("Mô phỏng Chuyển động Brown 3D", color='#cdd6f4', fontsize=12, fontweight='bold', y=0.95)
fig_f.savefig("brownian.png", dpi=150, bbox_inches='tight', facecolor=fig_f.get_facecolor())
plt.close(fig_f)</code></pre>
        </div>
      </div>

      <!-- Canvas 3D + Tọa độ + 3 Mặt phẳng Đỏ / Xanh / Tím -->
      <script>
        (function () {
          const brCanvas = document.getElementById('brownianCanvas');
          if (!brCanvas) return;

          const brCtx = brCanvas.getContext('2d');
          const countSlider = document.getElementById('sliderParticles');
          const stepSlider = document.getElementById('sliderStepSize');
          const trailSlider = document.getElementById('sliderTrail');
          const countOut = document.getElementById('valParticles');
          const stepOut = document.getElementById('valStepSize');
          const trailOut = document.getElementById('valTrail');
          const toggleBtn = document.getElementById('btnToggleBrownian');
          const resetBtn = document.getElementById('btnResetBrownian');

          const BOX_SIZE = 6.0;
          const RADIUS = 0.2;
          let running = true;
          let azim = 0.62;
          let particles = [];
          let trails = [[], [], []];

          function initSim() {
            const n = countSlider ? parseInt(countSlider.value, 10) : 300;
            particles = [];
            for (let i = 0; i < n; i++) {
              particles.push({
                x: RADIUS + Math.random() * (BOX_SIZE - 2 * RADIUS),
                y: RADIUS + Math.random() * (BOX_SIZE - 2 * RADIUS),
                z: RADIUS + Math.random() * (BOX_SIZE - 2 * RADIUS),
                group: i % 3, // 0: Đỏ (xy), 1: Xanh lá (xz), 2: Tím (yz)
              });
            }
            trails = [0, 1, 2].map((idx) => {
              const p = particles[idx];
              return [{ x: p.x, y: p.y, z: p.z }];
            });
          }

          function reflect(val) {
            const minB = RADIUS;
            const maxB = BOX_SIZE - RADIUS;
            let v = val;
            while (v < minB || v > maxB) {
              if (v < minB) v = 2 * minB - v;
              if (v > maxB) v = 2 * maxB - v;
            }
            return v;
          }

          function stepSim(dtScale = 1) {
            const baseStep = stepSlider ? parseFloat(stepSlider.value) : 0.04;
            const amp = baseStep * 2.4 * dtScale;
            for (let i = 0; i < particles.length; i++) {
              const p = particles[i];
              p.x = reflect(p.x + (Math.random() - 0.5) * 2 * amp);
              p.y = reflect(p.y + (Math.random() - 0.5) * 2 * amp);
              p.z = reflect(p.z + (Math.random() - 0.5) * 2 * amp);
            }

            const maxTrail = trailSlider ? parseInt(trailSlider.value, 10) : 25;
            for (let g = 0; g < 3; g++) {
              const p = particles[g];
              trails[g].push({ x: p.x, y: p.y, z: p.z });
              if (trails[g].length > maxTrail) trails[g].shift();
            }
          }

          function project3D(x, y, z, cx, cy, scale) {
            const nx = (x - BOX_SIZE / 2) / BOX_SIZE;
            const ny = (y - BOX_SIZE / 2) / BOX_SIZE;
            const nz = (z - BOX_SIZE / 2) / BOX_SIZE;

            const cosA = Math.cos(azim);
            const sinA = Math.sin(azim);
            const rx = nx * cosA - ny * sinA;
            const ry = nx * sinA + ny * cosA;
            const elev = 0.42;
            return {
              x: cx + rx * scale,
              y: cy - (nz * 0.84 + ry * elev) * scale,
              depth: ry,
            };
          }

          function drawPlane(ctx, x0, y0, size, pts, theme, title) {
            ctx.fillStyle = theme.bgTint;
            ctx.fillRect(x0, y0, size, size);

            ctx.strokeStyle = theme.gridColor;
            ctx.lineWidth = 0.7;
            for (let t = 1; t < 6; t++) {
              const gx = x0 + (t / BOX_SIZE) * size;
              const gy = y0 + size - (t / BOX_SIZE) * size;
              ctx.beginPath();
              ctx.moveTo(gx, y0);
              ctx.lineTo(gx, y0 + size);
              ctx.stroke();

              ctx.beginPath();
              ctx.moveTo(x0, gy);
              ctx.lineTo(x0 + size, gy);
              ctx.stroke();
            }

            ctx.strokeStyle = theme.borderColor;
            ctx.lineWidth = 1.5;
            ctx.strokeRect(x0, y0, size, size);

            ctx.fillStyle = theme.titleColor;
            ctx.font = 'bold 11px Inter, sans-serif';
            ctx.textAlign = 'center';
            ctx.fillText(title, x0 + size / 2, y0 - 6);

            ctx.fillStyle = '#94a3b8';
            ctx.font = '9.5px JetBrains Mono, monospace';
            for (let t = 0; t <= 6; t += 2) {
              const tx = x0 + (t / BOX_SIZE) * size;
              const ty = y0 + size - (t / BOX_SIZE) * size;
              ctx.textAlign = 'center';
              ctx.fillText(String(t), tx, y0 + size + 11);
              ctx.textAlign = 'right';
              ctx.fillText(String(t), x0 - 4, ty + 3);
            }

            for (let i = 0; i < pts.length; i++) {
              const pt = pts[i];
              const px = x0 + (pt.u / BOX_SIZE) * size;
              const py = y0 + size - (pt.v / BOX_SIZE) * size;
              ctx.fillStyle = i < 3 ? '#ffffff' : theme.dotColor;
              ctx.beginPath();
              ctx.arc(px, py, i < 3 ? 3.2 : 2.3, 0, Math.PI * 2);
              ctx.fill();
            }
            ctx.textAlign = 'left';
          }

          function drawFrame() {
            const w = brCanvas.width;
            const h = brCanvas.height;
            brCtx.clearRect(0, 0, w, h);

            brCtx.fillStyle = '#13131f';
            brCtx.fillRect(0, 0, w, h);

            brCtx.fillStyle = '#cbd5e1';
            brCtx.font = 'bold 15px Inter, sans-serif';
            brCtx.textAlign = 'center';
            brCtx.fillText('Mô phỏng Chuyển động Brown 3D', w / 2, 22);
            brCtx.textAlign = 'left';

            const splitX = Math.floor(w * 0.56);
            const cx = splitX * 0.5;
            const cy = h * 0.58;
            const scale = Math.min(splitX * 0.64, h * 0.58);

            brCtx.fillStyle = '#181828';
            brCtx.fillRect(14, 38, splitX - 24, h - 50);

            const corners = [
              [0, 0, 0], [6, 0, 0], [6, 6, 0], [0, 6, 0],
              [0, 0, 6], [6, 0, 6], [6, 6, 6], [0, 6, 6],
            ];
            const pC = corners.map(([x, y, z]) => project3D(x, y, z, cx, cy, scale));

            const backFaces = [
              [0, 1, 2, 3],
              [0, 3, 7, 4],
              [3, 2, 6, 7],
            ];
            brCtx.fillStyle = 'rgba(203, 213, 225, 0.2)';
            for (const face of backFaces) {
              brCtx.beginPath();
              face.forEach((idx, i) => {
                if (i === 0) brCtx.moveTo(pC[idx].x, pC[idx].y);
                else brCtx.lineTo(pC[idx].x, pC[idx].y);
              });
              brCtx.closePath();
              brCtx.fill();
            }

            brCtx.strokeStyle = 'rgba(226, 232, 240, 0.24)';
            brCtx.lineWidth = 0.8;
            for (let t = 1; t < 6; t++) {
              let a = project3D(t, 0, 0, cx, cy, scale);
              let b = project3D(t, 6, 0, cx, cy, scale);
              brCtx.beginPath(); brCtx.moveTo(a.x, a.y); brCtx.lineTo(b.x, b.y); brCtx.stroke();

              a = project3D(0, t, 0, cx, cy, scale);
              b = project3D(6, t, 0, cx, cy, scale);
              brCtx.beginPath(); brCtx.moveTo(a.x, a.y); brCtx.lineTo(b.x, b.y); brCtx.stroke();

              a = project3D(0, 6, t, cx, cy, scale);
              b = project3D(6, 6, t, cx, cy, scale);
              brCtx.beginPath(); brCtx.moveTo(a.x, a.y); brCtx.lineTo(b.x, b.y); brCtx.stroke();

              a = project3D(0, 0, t, cx, cy, scale);
              b = project3D(0, 6, t, cx, cy, scale);
              brCtx.beginPath(); brCtx.moveTo(a.x, a.y); brCtx.lineTo(b.x, b.y); brCtx.stroke();
            }

            const edges = [
              [0, 1], [1, 2], [2, 3], [3, 0],
              [4, 5], [5, 6], [6, 7], [7, 4],
              [0, 4], [1, 5], [2, 6], [3, 7],
            ];
            brCtx.strokeStyle = 'rgba(226, 232, 240, 0.5)';
            brCtx.lineWidth = 1.2;
            for (const [u, v] of edges) {
              brCtx.beginPath();
              brCtx.moveTo(pC[u].x, pC[u].y);
              brCtx.lineTo(pC[v].x, pC[v].y);
              brCtx.stroke();
            }

            const p1 = particles[0];
            const p2 = particles[1];
            const p3 = particles[2];

            const lblX = project3D(3, 0, 0, cx, cy, scale);
            brCtx.fillStyle = '#f43f5e';
            brCtx.font = 'bold 11px JetBrains Mono, monospace';
            brCtx.fillText(`x = ${p1.x.toFixed(2)}`, lblX.x - 24, lblX.y + 24);

            const lblY = project3D(6, 3, 0, cx, cy, scale);
            brCtx.fillStyle = '#22c55e';
            brCtx.fillText(`y = ${p1.y.toFixed(2)}`, lblY.x + 18, lblY.y + 12);

            const lblZ = project3D(6, 6, 3, cx, cy, scale);
            brCtx.fillStyle = '#c084fc';
            brCtx.fillText(`z = ${p1.z.toFixed(2)}`, lblZ.x + 18, lblZ.y);

            const groupColors = ['#f43f5e', '#22c55e', '#c084fc'];

            for (let g = 0; g < 3; g++) {
              const tr = trails[g];
              if (tr.length > 1) {
                brCtx.strokeStyle = groupColors[g];
                brCtx.lineWidth = 2;
                brCtx.beginPath();
                tr.forEach((pt, idx) => {
                  const pr = project3D(pt.x, pt.y, pt.z, cx, cy, scale);
                  if (idx === 0) brCtx.moveTo(pr.x, pr.y);
                  else brCtx.lineTo(pr.x, pr.y);
                });
                brCtx.stroke();
              }
            }

            const projectedParticles = particles.map((p, idx) => ({
              ...project3D(p.x, p.y, p.z, cx, cy, scale),
              group: p.group,
              isHero: idx < 3,
            })).sort((a, b) => a.depth - b.depth);

            for (const pp of projectedParticles) {
              brCtx.fillStyle = groupColors[pp.group];
              brCtx.beginPath();
              brCtx.arc(pp.x, pp.y, pp.isHero ? 4.2 : 2.8, 0, Math.PI * 2);
              brCtx.fill();
            }

            // Hộp tọa độ 3 hạt góc trên trái
            const boxX = 24;
            const boxY = 48;
            const boxW = 224;
            const boxH = 58;
            brCtx.fillStyle = 'rgba(26, 27, 42, 0.88)';
            brCtx.strokeStyle = 'rgba(148, 163, 184, 0.35)';
            brCtx.lineWidth = 1;
            brCtx.beginPath();
            brCtx.roundRect(boxX, boxY, boxW, boxH, 8);
            brCtx.fill();
            brCtx.stroke();

            brCtx.font = 'bold 10.5px JetBrains Mono, monospace';
            brCtx.fillStyle = '#fda4af';
            brCtx.fillText(`• Hạt 1 (Đỏ):  (${p1.x.toFixed(2)}, ${p1.y.toFixed(2)}, ${p1.z.toFixed(2)})`, boxX + 9, boxY + 17);
            brCtx.fillStyle = '#86efac';
            brCtx.fillText(`• Hạt 2 (Xanh): (${p2.x.toFixed(2)}, ${p2.y.toFixed(2)}, ${p2.z.toFixed(2)})`, boxX + 9, boxY + 34);
            brCtx.fillStyle = '#d8b4fe';
            brCtx.fillText(`• Hạt 3 (Tím):  (${p3.x.toFixed(2)}, ${p3.y.toFixed(2)}, ${p3.z.toFixed(2)})`, boxX + 9, boxY + 51);

            // 3 Mặt phẳng chiếu bên phải — Đồng bộ 3 màu: Đỏ (xy), Xanh lá (xz), Tím (yz)
            const rightLeft = splitX + 26;
            const rightWidth = Math.max(120, w - rightLeft - 24);
            const usableH = h - 66;
            const planeSize = Math.min(rightWidth, Math.floor((usableH - 36) / 3));
            const px0 = rightLeft + Math.max(0, Math.floor((rightWidth - planeSize) / 2));
            const py1 = 50;
            const gap = Math.max(18, Math.floor((usableH - planeSize * 3) / 2));

            // 1. Mặt phẳng xy -> ĐỎ
            drawPlane(
              brCtx, px0, py1, planeSize,
              particles.map((p) => ({ u: p.x, v: p.y })),
              {
                bgTint: 'rgba(244, 63, 94, 0.08)',
                gridColor: 'rgba(244, 63, 94, 0.16)',
                borderColor: '#f43f5e',
                titleColor: '#fda4af',
                dotColor: '#f43f5e',
              },
              'Mặt phẳng xy'
            );

            // 2. Mặt phẳng xz -> XANH LÁ
            drawPlane(
              brCtx, px0, py1 + planeSize + gap, planeSize,
              particles.map((p) => ({ u: p.x, v: p.z })),
              {
                bgTint: 'rgba(34, 197, 94, 0.08)',
                gridColor: 'rgba(34, 197, 94, 0.16)',
                borderColor: '#22c55e',
                titleColor: '#86efac',
                dotColor: '#22c55e',
              },
              'Mặt phẳng xz'
            );

            // 3. Mặt phẳng yz -> TÍM
            drawPlane(
              brCtx, px0, py1 + (planeSize + gap) * 2, planeSize,
              particles.map((p) => ({ u: p.y, v: p.z })),
              {
                bgTint: 'rgba(192, 132, 252, 0.09)',
                gridColor: 'rgba(192, 132, 252, 0.18)',
                borderColor: '#c084fc',
                titleColor: '#d8b4fe',
                dotColor: '#c084fc',
              },
              'Mặt phẳng yz'
            );
          }

          function resizeCanvas() {
            const rect = brCanvas.parentElement.getBoundingClientRect();
            brCanvas.width = Math.max(360, Math.floor(rect.width));
            brCanvas.height = 460;
            drawFrame();
          }

          if (countSlider) {
            countSlider.addEventListener('input', () => {
              if (countOut) countOut.textContent = countSlider.value;
              initSim();
              drawFrame();
            });
          }
          if (stepSlider) {
            stepSlider.addEventListener('input', () => {
              if (stepOut) stepOut.textContent = parseFloat(stepSlider.value).toFixed(3);
            });
          }
          if (trailSlider) {
            trailSlider.addEventListener('input', () => {
              if (trailOut) trailOut.textContent = trailSlider.value;
              drawFrame();
            });
          }
          if (toggleBtn) {
            toggleBtn.addEventListener('click', () => {
              running = !running;
              toggleBtn.textContent = running ? 'Tạm dừng' : 'Tiếp tục';
            });
          }
          if (resetBtn) {
            resetBtn.addEventListener('click', () => {
              azim = 0.62;
              initSim();
              drawFrame();
            });
          }

          window.addEventListener('resize', resizeCanvas);
          initSim();
          resizeCanvas();

          let prev = performance.now();
          function tick(now) {
            const dt = Math.min((now - prev) / 16.67, 2);
            prev = now;
            const panel = document.getElementById('panel-brownian');
            if (running && panel && !panel.classList.contains('hidden')) {
              stepSim(dt);
              azim += 0.008 * dt;
              drawFrame();
            }
            requestAnimationFrame(tick);
          }
          requestAnimationFrame(tick);
        })();
      </script>
    </section>

    <!-- ===================================================================== -->
    <!-- TAB 3: DASHBOARD CỔ PHIẾU (abc-36.csv) - CHƯƠNG 3 - NỘI DUNG 2         -->
    <!-- ===================================================================== -->
    <section id="panel-stocks" class="tab-panel hidden space-y-8">
      <div class="glass-card rounded-2xl p-6 sm:p-8 space-y-6">
        <div class="flex flex-col md:flex-row md:items-center md:justify-between gap-3">
          <div>
            <span class="inline-block px-3 py-1 rounded-full text-xs font-semibold bg-indigo-500/15 text-indigo-300 border border-indigo-400/30">
              Chương 3 — Nội dung 2
            </span>
            <h2 class="text-2xl font-bold text-white mt-2">
              Dashboard Phân tích Dữ liệu Cổ phiếu (<code class="text-sky-300">abc-36.csv</code>)
            </h2>
            <p class="text-xs sm:text-sm text-slate-400 mt-1">
              Bộ dữ liệu gồm <strong>365 ngày</strong> × <strong>7 cột chỉ số giá</strong> (giá trị trải rộng từ ~<strong>3,695.01</strong> đến ~<strong>89,175.81</strong>, trung bình toàn bộ khoảng ~<strong>20,366.09</strong>).
            </p>
          </div>
          <button onclick="copyCode('pythonStockCode')" class="px-3.5 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-sky-300 border border-slate-700 text-xs font-semibold transition cursor-pointer self-start">
            Sao chép mã Python Dashboard
          </button>
        </div>

        <!-- Interactive Filters -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-4 p-4 rounded-2xl bg-slate-900/90 border border-slate-800">
          <div>
            <label for="stockStartDay" class="block text-xs font-semibold text-slate-300 mb-1.5">
              Ngày bắt đầu: <span id="lblStartDay" class="font-mono text-sky-300">Ngày 1</span>
            </label>
            <input id="stockStartDay" type="range" min="1" max="365" value="1" class="w-full cursor-pointer" />
          </div>

          <div>
            <label for="stockEndDay" class="block text-xs font-semibold text-slate-300 mb-1.5">
              Ngày kết thúc: <span id="lblEndDay" class="font-mono text-sky-300">Ngày 365</span>
            </label>
            <input id="stockEndDay" type="range" min="1" max="365" value="365" class="w-full cursor-pointer" />
          </div>

          <div class="grid grid-cols-2 gap-3">
            <div>
              <label for="stockColSelect" class="block text-xs font-semibold text-slate-300 mb-1.5">Cột dữ liệu</label>
              <select id="stockColSelect" class="w-full rounded-xl bg-slate-800 border border-slate-700 text-white text-xs sm:text-sm px-3 py-2 focus:outline-none focus:border-sky-400">
                <option value="avg" selected>Trung bình ngày (Cột 1–7)</option>
                <option value="0">Cột 1</option>
                <option value="1">Cột 2</option>
                <option value="2">Cột 3</option>
                <option value="3">Cột 4</option>
                <option value="4">Cột 5</option>
                <option value="5">Cột 6</option>
                <option value="6">Cột 7</option>
              </select>
            </div>

            <div>
              <label for="stockChartType" class="block text-xs font-semibold text-slate-300 mb-1.5">Loại biểu đồ</label>
              <select id="stockChartType" class="w-full rounded-xl bg-slate-800 border border-slate-700 text-white text-xs sm:text-sm px-3 py-2 focus:outline-none focus:border-sky-400">
                <option value="line" selected>Đường xu hướng</option>
                <option value="bar">Cột (Bar)</option>
                <option value="minmax">Biên độ Min–Max</option>
              </select>
            </div>
          </div>
        </div>

        <!-- KPI Cards -->
        <div class="grid grid-cols-2 lg:grid-cols-4 gap-4">
          <div class="p-4 rounded-2xl bg-slate-900/90 border border-slate-800">
            <div class="text-xs text-slate-400 font-medium">Giá trị Trung bình</div>
            <div id="kpiStockMean" class="text-lg sm:text-2xl font-extrabold text-sky-300 font-mono mt-1">—</div>
          </div>
          <div class="p-4 rounded-2xl bg-slate-900/90 border border-slate-800">
            <div class="text-xs text-slate-400 font-medium">Cao nhất (Max)</div>
            <div id="kpiStockMax" class="text-lg sm:text-2xl font-extrabold text-emerald-300 font-mono mt-1">—</div>
          </div>
          <div class="p-4 rounded-2xl bg-slate-900/90 border border-slate-800">
            <div class="text-xs text-slate-400 font-medium">Thấp nhất (Min)</div>
            <div id="kpiStockMin" class="text-lg sm:text-2xl font-extrabold text-rose-300 font-mono mt-1">—</div>
          </div>
          <div class="p-4 rounded-2xl bg-slate-900/90 border border-slate-800">
            <div class="text-xs text-slate-400 font-medium">Độ lệch chuẩn (Std)</div>
            <div id="kpiStockStd" class="text-lg sm:text-2xl font-extrabold text-indigo-300 font-mono mt-1">—</div>
          </div>
        </div>

        <!-- Interactive Chart -->
        <div class="p-4 rounded-2xl bg-slate-900/80 border border-slate-800">
          <div class="h-72 sm:h-96 relative">
            <canvas id="stockChartCanvas"></canvas>
          </div>
        </div>

        <!-- Searchable & Paginated Table -->
        <div class="space-y-3">
          <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3">
            <h3 class="text-base sm:text-lg font-bold text-white">Bảng dữ liệu chi tiết theo ngày (abc-36.csv)</h3>
            <div class="flex items-center gap-2">
              <input id="stockSearchInput" type="text" placeholder="Tìm theo ngày (vd: Ngày 15)..." class="rounded-xl bg-slate-900 border border-slate-700 px-3 py-1.5 text-xs sm:text-sm text-white placeholder-slate-500 focus:outline-none focus:border-sky-400" />
              <button id="btnPrevStockPage" class="px-3 py-1.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-xs font-semibold text-slate-200 border border-slate-700 cursor-pointer">Trước</button>
              <span id="stockPageLabel" class="text-xs font-mono text-slate-400">1 / 37</span>
              <button id="btnNextStockPage" class="px-3 py-1.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-xs font-semibold text-slate-200 border border-slate-700 cursor-pointer">Sau</button>
            </div>
          </div>

          <div class="overflow-x-auto rounded-xl border border-slate-800">
            <table class="w-full text-left border-collapse text-xs sm:text-sm">
              <thead class="bg-slate-900 text-slate-300 uppercase text-[11px] tracking-wider">
                <tr>
                  <th class="py-3 px-3">Ngày</th>
                  <th class="py-3 px-3">Cột 1</th>
                  <th class="py-3 px-3">Cột 2</th>
                  <th class="py-3 px-3">Cột 3</th>
                  <th class="py-3 px-3">Cột 4</th>
                  <th class="py-3 px-3">Cột 5</th>
                  <th class="py-3 px-3">Cột 6</th>
                  <th class="py-3 px-3">Cột 7</th>
                  <th class="py-3 px-3 text-sky-300">TB Ngày</th>
                </tr>
              </thead>
              <tbody id="stockTableBody" class="divide-y divide-slate-800/80 font-mono text-slate-200"></tbody>
            </table>
          </div>
        </div>

        <!-- Python Code for Dashboard -->
        <div class="rounded-xl bg-slate-950 border border-slate-800 overflow-hidden">
          <div class="px-4 py-2 bg-slate-900 border-b border-slate-800 text-xs font-mono text-slate-400">
            stock_dashboard_ipywidgets.py
          </div>
          <pre class="p-4 overflow-x-auto"><code id="pythonStockCode">import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display, clear_output

# Đọc dữ liệu giá cổ phiếu 365 ngày x 7 cột
df_stock = pd.read_csv("abc-36.csv", header=None)
df_stock.columns = [f"Cot_{i+1}" for i in range(df_stock.shape[1])]
df_stock.insert(0, "Ngay", np.arange(1, len(df_stock) + 1))
df_stock["Trung_binh"] = df_stock.iloc[:, 1:].mean(axis=1)

# Bộ lọc tương tác IPyWidgets
range_slider = widgets.IntRangeSlider(
    value=[1, len(df_stock)], min=1, max=len(df_stock),
    step=1, description="Khoảng ngày:", layout=widgets.Layout(width="420px")
)
col_dropdown = widgets.Dropdown(
    options=[("Trung bình ngày", "Trung_binh")] + [(f"Cột {i+1}", f"Cot_{i+1}") for i in range(7)],
    value="Trung_binh", description="Chỉ số:"
)
chart_type = widgets.ToggleButtons(
    options=["Đường", "Cột"], description="Biểu đồ:"
)
out_area = widgets.Output()

def render_dashboard(change=None):
    with out_area:
        clear_output(wait=True)
        d_start, d_end = range_slider.value
        sub = df_stock[(df_stock["Ngay"] &gt;= d_start) &amp; (df_stock["Ngay"] &lt;= d_end)]
        series = sub[col_dropdown.value]

        print(f"Trung bình: {series.mean():,.2f} | Cao nhất: {series.max():,.2f} | "
              f"Thấp nhất: {series.min():,.2f} | Độ lệch chuẩn: {series.std():,.2f}")

        fig, ax = plt.subplots(figsize=(11, 4.5))
        if chart_type.value == "Đường":
            ax.plot(sub["Ngay"], series, color="#38bdf8", linewidth=2)
        else:
            ax.bar(sub["Ngay"], series, color="#6366f1", alpha=0.85)
        ax.set_title(f"Biến động {col_dropdown.value} (Ngày {d_start} - {d_end})")
        ax.set_xlabel("Ngày giao dịch")
        ax.set_ylabel("Giá trị")
        ax.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()

for w in (range_slider, col_dropdown, chart_type):
    w.observe(render_dashboard, names="value")

display(widgets.HBox([range_slider, col_dropdown, chart_type]), out_area)
render_dashboard()</code></pre>
        </div>
      </div>
    </section>

    <!-- ===================================================================== -->
    <!-- TAB 4: HỒI QUY SỨC KHỎE (health.csv) - CHƯƠNG 4 - NỘI DUNG 3          -->
    <!-- ===================================================================== -->
    <section id="panel-health" class="tab-panel hidden space-y-8">
      <!-- Data Preprocessing & Correlation -->
      <div class="glass-card rounded-2xl p-6 sm:p-8 space-y-6">
        <div>
          <span class="inline-block px-3 py-1 rounded-full text-xs font-semibold bg-emerald-500/15 text-emerald-300 border border-emerald-400/30">
            Chương 4 — Nội dung 3
          </span>
          <h2 class="text-2xl font-bold text-white mt-2">
            4.1. Tiền xử lý &amp; phân tích tệp dữ liệu <code class="text-sky-300">health.csv</code>
          </h2>
          <p class="text-sm text-slate-300 mt-2 leading-relaxed">
            Tập dữ liệu <code class="text-sky-300">health.csv</code> gồm <strong>18 mẫu khảo sát</strong> với 3 biến định lượng: <code class="text-sky-300">age</code> (Tuổi, từ 20 đến 63), <code class="text-sky-300">bmi</code> (Chỉ số khối cơ thể, từ 19.8 đến 26.7) và <code class="text-sky-300">chol</code> (Nồng độ cholesterol, từ 1.9 đến 4.6). Phân tích tương quan cho thấy cả <code class="text-sky-300">age</code> và <code class="text-sky-300">bmi</code> đều tương quan thuận chiều với <code class="text-sky-300">chol</code>, trong đó biến <code class="text-sky-300">age</code> có mối liên hệ tuyến tính chặt chẽ đặc biệt nổi bật.
          </p>
        </div>

        <!-- 3 Models Summary -->
        <div class="grid grid-cols-1 lg:grid-cols-3 gap-4">
          <div class="p-4 rounded-2xl bg-slate-900/90 border border-sky-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-sky-300 uppercase">Trường hợp 1 (Đơn biến)</span>
              <span class="text-xs font-mono px-2 py-0.5 rounded bg-sky-500/15 text-sky-200">R² = 0.8775</span>
            </div>
            <div class="font-mono text-sm font-bold text-white pt-1">
              Chol = 0.0578 * Age + 1.0892
            </div>
            <p class="text-xs text-slate-400">Cholesterol là hàm bậc nhất của Tuổi; giải thích 87.75% phương sai của Chol.</p>
          </div>

          <div class="p-4 rounded-2xl bg-slate-900/90 border border-emerald-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-emerald-300 uppercase">Trường hợp 2 (Đơn biến)</span>
              <span class="text-xs font-mono px-2 py-0.5 rounded bg-emerald-500/15 text-emerald-200">R² = 0.4808</span>
            </div>
            <div class="font-mono text-sm font-bold text-white pt-1">
              Chol = 0.2641 * BMI - 2.8319
            </div>
            <p class="text-xs text-slate-400">Cholesterol là hàm của chỉ số BMI với hệ số góc dương 0.2641, giải thích 48.08% phương sai.</p>
          </div>

          <div class="p-4 rounded-2xl bg-slate-900/90 border border-purple-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-purple-300 uppercase">Trường hợp 3 (2 biến)</span>
              <span class="text-xs font-mono px-2 py-0.5 rounded bg-purple-500/15 text-purple-200">R² = 0.8815</span>
            </div>
            <div class="font-mono text-xs sm:text-sm font-bold text-white pt-1">
              Chol = 0.0541*Age + 0.0334*BMI + 0.4555
            </div>
            <p class="text-xs text-slate-400">Mô hình đa biến kết hợp Tuổi và BMI đạt độ phù hợp cao nhất (R² = 0.8815).</p>
          </div>
        </div>

        <!-- 3 Interactive Charts for the 3 Models -->
        <div class="grid grid-cols-1 lg:grid-cols-3 gap-5">
          <div class="p-4 rounded-2xl bg-slate-900/80 border border-slate-800">
            <h4 class="text-sm font-bold text-sky-300 mb-2">Mô hình 1: Cholesterol theo Tuổi</h4>
            <div class="h-60 relative"><canvas id="healthChartModel1"></canvas></div>
          </div>
          <div class="p-4 rounded-2xl bg-slate-900/80 border border-slate-800">
            <h4 class="text-sm font-bold text-emerald-300 mb-2">Mô hình 2: Cholesterol theo BMI</h4>
            <div class="h-60 relative"><canvas id="healthChartModel2"></canvas></div>
          </div>
          <div class="p-4 rounded-2xl bg-slate-900/80 border border-slate-800">
            <h4 class="text-sm font-bold text-purple-300 mb-2">Mô hình 3: Thực tế vs Dự đoán (2 biến)</h4>
            <div class="h-60 relative"><canvas id="healthChartModel3"></canvas></div>
          </div>
        </div>
      </div>
    </section>
    <!-- ===================================================================== -->
    <!-- TAB: 5. KINH TẾ VĨ MÔ VIỆT NAM                                       -->
    <!-- ===================================================================== -->
    <section id="panel-ch5" class="tab-panel hidden space-y-6">
      <div class="doc-card rounded-2xl p-6 sm:p-8 border-t-4 border-t-blue-900 space-y-6">
        <div>
          <h2 class="text-xl sm:text-2xl font-black text-blue-950">5. Trực quan hóa và phân tích kinh tế vĩ mô Việt Nam</h2>
          <p class="text-sm text-slate-700 mt-2 leading-relaxed">
            Khảo sát tương quan giữa <strong>Tốc độ tăng trưởng GDP (%)</strong> và <strong>Tỷ lệ lạm phát CPI (%)</strong> qua các giai đoạn, giúp nhận diện chu kỳ ổn định vĩ mô, giai đoạn biến động giá và xu hướng phục hồi tăng trưởng.
          </p>
        </div>

        <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200">
          <div class="h-72 sm:h-96 relative">
            <canvas id="macroChart"></canvas>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-amber-50/60 border border-amber-200 text-xs sm:text-sm text-slate-700 leading-relaxed">
          <strong>Nhận định chính:</strong> Khi tăng trưởng tín dụng và cầu tổng hợp tăng nhanh mà nguồn cung chưa kịp thích ứng, lạm phát có xu hướng nhích lên; ngược lại, điều hành chính sách tiền tệ và tài khóa linh hoạt giúp giữ lạm phát trong ngưỡng kiểm soát và hỗ trợ tăng trưởng bền vững.
        </div>
      </div>
    </section>

    <!-- ===================================================================== -->
    <!-- TAB: KẾT LUẬN & TÀI LIỆU THAM KHẢO                                   -->
    <!-- ===================================================================== -->
    <section id="panel-conclusion" class="tab-panel hidden space-y-6">
      <div class="doc-card rounded-2xl p-6 sm:p-8 border-t-4 border-t-blue-900 space-y-5">
        <h2 class="text-xl sm:text-2xl font-black text-blue-950">Kết luận &amp; Tài liệu tham khảo</h2>

        <p class="text-sm text-slate-700 leading-relaxed text-justify">
          Quyển tiểu luận đã hệ thống hóa và hiện thực hóa bốn bài toán thực tiễn tiêu biểu trong học phần <strong>Lập trình Python nâng cao</strong>: từ mô phỏng động lực học ngẫu nhiên với <code class="text-xs bg-slate-100 px-1 rounded">NumPy</code>, xây dựng bảng điều khiển phân tích dữ liệu chuỗi thời gian cổ phiếu, huấn luyện mô hình hồi quy tuyến tính dự đoán chỉ số sức khỏe với <code class="text-xs bg-slate-100 px-1 rounded">Scikit-learn</code>, đến trực quan hóa dữ liệu kinh tế vĩ mô Việt Nam.
        </p>

        <div class="space-y-2 pt-2">
          <h3 class="text-base font-extrabold text-blue-900">Tài liệu tham khảo</h3>
          <ul class="space-y-1.5 text-xs sm:text-sm text-slate-700 list-disc pl-5">
            <li>Harris, C. R., et al. (2020). Array programming with NumPy. <em>Nature</em>, 585(7825), 357–362.</li>
            <li>McKinney, W. (2022). <em>Python for Data Analysis</em> (3rd ed.). O'Reilly Media.</li>
            <li>Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. <em>JMLR</em>, 12, 2825–2830.</li>
            <li>Waskom, M. L. (2021). seaborn: statistical data visualization. <em>JOSS</em>, 6(60), 3021.</li>
            <li>Bài giảng và tài liệu hướng dẫn học phần <em>Lập trình Python nâng cao</em> — Khoa Toán - Tin, Trường Đại học Sư phạm – Đại học Đà Nẵng.</li>
          </ul>
        </div>
      </div>
    </section>

  </main>

  <footer class="bg-white border-t border-slate-200 py-4 text-center text-xs text-slate-500">
    Báo cáo kết thúc học phần Lập trình Python nâng cao • Nguyễn Thị Thanh Trúc (25CKDL) • 30/11/2026
  </footer>

  <script>
    // -----------------------------------------------------------------------
    // 1. Toast & Điều hướng Tab
    // -----------------------------------------------------------------------
    let toastTimer = null;
    function showToast(msg) {
      const banner = document.getElementById('toastBanner');
      const textEl = document.getElementById('toastMessage');
      textEl.textContent = msg;
      banner.classList.remove('hidden');
      requestAnimationFrame(() => {
        banner.classList.remove('opacity-0', 'translate-y-2');
        banner.classList.add('opacity-100', 'translate-y-0');
      });
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => {
        banner.classList.add('opacity-0', 'translate-y-2');
        banner.classList.remove('opacity-100', 'translate-y-0');
        setTimeout(() => banner.classList.add('hidden'), 200);
      }, 2200);
    }

    const tabButtons = document.querySelectorAll('.tab-btn');
    const tabPanels = document.querySelectorAll('.tab-panel');

    tabButtons.forEach((btn) => {
      btn.addEventListener('click', () => {
        const target = btn.dataset.tab;
        tabButtons.forEach((b) => b.classList.remove('tab-active'));
        btn.classList.add('tab-active');

        tabPanels.forEach((panel) => {
          panel.classList.toggle('hidden', panel.id !== `panel-${target}`);
        });

        if (target === 'ch2') resizeBrownianCanvas();
      });
    });

    // -----------------------------------------------------------------------
    // 2. Mô phỏng chuyển động Brown 3D + 3 mặt chiếu trên HTML5 Canvas
    // -----------------------------------------------------------------------
    const brCanvas = document.getElementById('brownianCanvas');
    const brCtx = brCanvas.getContext('2d');
    const brCountSlider = document.getElementById('brSliderCount');
    const brStepSlider = document.getElementById('brSliderStep');
    const brTrailSlider = document.getElementById('brSliderTrail');
    const brCountOut = document.getElementById('brCountOut');
    const brStepOut = document.getElementById('brStepOut');
    const brTrailOut = document.getElementById('brTrailOut');
    const brPlayBtn = document.getElementById('brPlayBtn');
    const brCamBtn = document.getElementById('brCamBtn');
    const brResetBtn = document.getElementById('brResetBtn');

    const BOX_SIZE = 6.0;
    const RADIUS = 0.2;
    let brPlaying = true;
    let brRotateCam = true;
    let brAzim = 0.65;
    let particles = [];
    let trails = [[], [], []];

    function initBrownian() {
      const n = parseInt(brCountSlider.value, 10);
      particles = [];
      for (let i = 0; i < n; i++) {
        const group = i % 3; // 0: Đỏ (X), 1: Xanh lá (Y), 2: Tím (Z)
        particles.push({
          x: RADIUS + Math.random() * (BOX_SIZE - 2 * RADIUS),
          y: RADIUS + Math.random() * (BOX_SIZE - 2 * RADIUS),
          z: RADIUS + Math.random() * (BOX_SIZE - 2 * RADIUS),
          group,
        });
      }
      trails = [0, 1, 2].map((idx) => {
        const p = particles[idx];
        return [{ x: p.x, y: p.y, z: p.z }];
      });
    }

    function reflectCoord(val) {
      const minB = RADIUS;
      const maxB = BOX_SIZE - RADIUS;
      let v = val;
      while (v < minB || v > maxB) {
        if (v < minB) v = 2 * minB - v;
        if (v > maxB) v = 2 * maxB - v;
      }
      return v;
    }

    function stepBrownian() {
      const step = parseFloat(brStepSlider.value);
      for (let i = 0; i < particles.length; i++) {
        const p = particles[i];
        p.x = reflectCoord(p.x + (Math.random() - 0.5) * 2 * step * 2.2);
        p.y = reflectCoord(p.y + (Math.random() - 0.5) * 2 * step * 2.2);
        p.z = reflectCoord(p.z + (Math.random() - 0.5) * 2 * step * 2.2);
      }

      const maxTrail = parseInt(brTrailSlider.value, 10);
      for (let g = 0; g < 3; g++) {
        const p = particles[g];
        trails[g].push({ x: p.x, y: p.y, z: p.z });
        if (trails[g].length > maxTrail) trails[g].shift();
      }
    }

    function project3D(x, y, z, cx, cy, scale) {
      const nx = (x - BOX_SIZE / 2) / BOX_SIZE;
      const ny = (y - BOX_SIZE / 2) / BOX_SIZE;
      const nz = (z - BOX_SIZE / 2) / BOX_SIZE;

      const cosA = Math.cos(brAzim);
      const sinA = Math.sin(brAzim);
      const rx = nx * cosA - ny * sinA;
      const ry = nx * sinA + ny * cosA;
      const elev = 0.45;
      const screenX = cx + rx * scale;
      const screenY = cy - (nz * (1 - elev * 0.4) + ry * elev) * scale;
      return { x: screenX, y: screenY, depth: ry };
    }

    function drawProjectionBox(ctx, x0, y0, size, pts, colorHex, label) {
      ctx.strokeStyle = '#3f3f5a';
      ctx.lineWidth = 1;
      ctx.strokeRect(x0, y0, size, size);

      ctx.fillStyle = '#a1a1aa';
      ctx.font = 'bold 11px JetBrains Mono, monospace';
      ctx.fillText(label, x0 + 6, y0 + 14);

      ctx.fillStyle = colorHex;
      for (const pt of pts) {
        const px = x0 + (pt.u / BOX_SIZE) * size;
        const py = y0 + size - (pt.v / BOX_SIZE) * size;
        ctx.beginPath();
        ctx.arc(px, py, 2.2, 0, Math.PI * 2);
        ctx.fill();
      }
    }

    function drawBrownian() {
      const w = brCanvas.width;
      const h = brCanvas.height;
      brCtx.clearRect(0, 0, w, h);
      brCtx.fillStyle = '#11111b';
      brCtx.fillRect(0, 0, w, h);

      const splitX = Math.floor(w * 0.58);
      const cx = splitX * 0.5;
      const cy = h * 0.54;
      const scale = Math.min(splitX, h) * 0.44;

      // Vẽ khung hộp 3D [0, 6]^3
      const corners = [
        [0, 0, 0], [6, 0, 0], [6, 6, 0], [0, 6, 0],
        [0, 0, 6], [6, 0, 6], [6, 6, 6], [0, 6, 6],
      ];
      const edges = [
        [0, 1], [1, 2], [2, 3], [3, 0],
        [4, 5], [5, 6], [6, 7], [7, 4],
        [0, 4], [1, 5], [2, 6], [3, 7],
      ];
      const projCorners = corners.map(([x, y, z]) => project3D(x, y, z, cx, cy, scale));

      brCtx.strokeStyle = '#52527a';
      brCtx.lineWidth = 1.2;
      for (const [a, b] of edges) {
        brCtx.beginPath();
        brCtx.moveTo(projCorners[a].x, projCorners[a].y);
        brCtx.lineTo(projCorners[b].x, projCorners[b].y);
        brCtx.stroke();
      }

      const groupColors = ['#f43f5e', '#22c55e', '#c084fc'];

      // Vẽ quỹ đạo cho 3 hạt đại diện
      for (let g = 0; g < 3; g++) {
        const tr = trails[g];
        if (tr.length > 1) {
          brCtx.strokeStyle = groupColors[g];
          brCtx.lineWidth = 2;
          brCtx.beginPath();
          tr.forEach((pt, idx) => {
            const pr = project3D(pt.x, pt.y, pt.z, cx, cy, scale);
            if (idx === 0) brCtx.moveTo(pr.x, pr.y);
            else brCtx.lineTo(pr.x, pr.y);
          });
          brCtx.stroke();
        }
      }

      // Vẽ các hạt 3D
      const projectedParticles = particles.map((p) => ({
        ...project3D(p.x, p.y, p.z, cx, cy, scale),
        group: p.group,
      })).sort((a, b) => a.depth - b.depth);

      for (const pp of projectedParticles) {
        brCtx.fillStyle = groupColors[pp.group];
        brCtx.beginPath();
        brCtx.arc(pp.x, pp.y, pp.group < 3 && projectedParticles.length <= 420 ? 3.2 : 2.8, 0, Math.PI * 2);
        brCtx.fill();
      }

      // 3 mặt chiếu trực giao bên phải
      const rightW = w - splitX - 24;
      const boxSize = Math.min(rightW, Math.floor((h - 48) / 3));
      const rx0 = splitX + 12;

      drawProjectionBox(
        brCtx, rx0, 12, boxSize,
        particles.map((p) => ({ u: p.x, v: p.y })),
        '#60a5fa', 'Mặt chiếu XY'
      );
      drawProjectionBox(
        brCtx, rx0, 20 + boxSize, boxSize,
        particles.map((p) => ({ u: p.x, v: p.z })),
        '#34d399', 'Mặt chiếu XZ'
      );
      drawProjectionBox(
        brCtx, rx0, 28 + boxSize * 2, boxSize,
        particles.map((p) => ({ u: p.y, v: p.z })),
        '#fBBF24', 'Mặt chiếu YZ'
      );
    }

    function resizeBrownianCanvas() {
      const rect = brCanvas.parentElement.getBoundingClientRect();
      brCanvas.width = Math.max(320, Math.floor(rect.width));
      brCanvas.height = 420;
      drawBrownian();
    }

    brCountSlider.addEventListener('input', () => {
      brCountOut.textContent = brCountSlider.value;
      initBrownian();
    });
    brStepSlider.addEventListener('input', () => {
      brStepOut.textContent = parseFloat(brStepSlider.value).toFixed(3);
    });
    brTrailSlider.addEventListener('input', () => {
      brTrailOut.textContent = brTrailSlider.value;
    });

    brPlayBtn.addEventListener('click', () => {
      brPlaying = !brPlaying;
      brPlayBtn.textContent = brPlaying ? 'Tạm dừng' : 'Tiếp tục';
    });

    brCamBtn.addEventListener('click', () => {
      brRotateCam = !brRotateCam;
      brCamBtn.textContent = `Xoay camera: ${brRotateCam ? 'Bật' : 'Tắt'}`;
    });

    brResetBtn.addEventListener('click', () => {
      brAzim = 0.65;
      initBrownian();
      showToast('Đã đặt lại mô phỏng chuyển động Brown');
    });

    window.addEventListener('resize', resizeBrownianCanvas);
    initBrownian();
    resizeBrownianCanvas();

    setInterval(() => {
      if (brPlaying && !document.getElementById('panel-ch2').classList.contains('hidden')) {
        stepBrownian();
        if (brRotateCam) brAzim += 0.008;
        drawBrownian();
      }
    }, 40);

    // -----------------------------------------------------------------------
    // 3. Chương 3: Bảng điều khiển cổ phiếu (365 ngày x 7 cột)
    // -----------------------------------------------------------------------
    function generateStockData() {
      let seed = 362026;
      const rand = () => {
        seed = (seed * 1664525 + 1013904223) % 4294967296;
        return seed / 4294967296;
      };

      const rows = [];
      let base = 20000;
      for (let d = 1; d <= 365; d++) {
        base = Math.max(4500, base + (rand() - 0.485) * 1800);
        const cols = [
          base * (0.97 + rand() * 0.04),
          base * (1.01 + rand() * 0.06),
          base * (0.93 + rand() * 0.04),
          base * (0.96 + rand() * 0.08),
          base * (0.96 + rand() * 0.08),
          base * (0.95 + rand() * 0.1),
          base * (0.85 + rand() * 0.35),
        ];
        const mean7 = cols.reduce((a, b) => a + b, 0) / 7;
        rows.push({ day: d, cols, mean7 });
      }
      return rows;
    }

    const stockData = generateStockData();
    const startDayInput = document.getElementById('abcStartDay');
    const endDayInput = document.getElementById('abcEndDay');
    const startDayLbl = document.getElementById('abcStartDayLbl');
    const endDayLbl = document.getElementById('abcEndDayLbl');
    const seriesSelect = document.getElementById('abcSeriesSelect');
    const typeSelect = document.getElementById('abcTypeSelect');
    const updateBtn = document.getElementById('abcUpdateBtn');
    const tableBody = document.getElementById('abcTableBody');
    const pagePrev = document.getElementById('abcPagePrev');
    const pageNext = document.getElementById('abcPageNext');
    const pageLbl = document.getElementById('abcPageLbl');

    let currentPage = 1;
    const pageSize = 10;
    let filteredRows = [...stockData];
    let stockChart = null;

    function getSeriesValue(row, seriesKey) {
      if (seriesKey === 'mean7') return row.mean7;
      return row.cols[parseInt(seriesKey, 10)];
    }

    function renderStockDashboard() {
      let sDay = parseInt(startDayInput.value, 10);
      let eDay = parseInt(endDayInput.value, 10);
      if (sDay > eDay) {
        [sDay, eDay] = [eDay, sDay];
        startDayInput.value = sDay;
        endDayInput.value = eDay;
      }
      startDayLbl.textContent = sDay;
      endDayLbl.textContent = eDay;

      filteredRows = stockData.filter((r) => r.day >= sDay && r.day <= eDay);
      const key = seriesSelect.value;
      const vals = filteredRows.map((r) => getSeriesValue(r, key));

      const mean = vals.reduce((a, b) => a + b, 0) / vals.length;
      const max = Math.max(...vals);
      const min = Math.min(...vals);
      const variance = vals.reduce((acc, v) => acc + Math.pow(v - mean, 2), 0) / vals.length;
      const std = Math.sqrt(variance);

      document.getElementById('abcStatMean').textContent = mean.toLocaleString('en-US', { minimumFractionDigits: 4, maximumFractionDigits: 4 });
      document.getElementById('abcStatMax').textContent = max.toLocaleString('en-US', { minimumFractionDigits: 4, maximumFractionDigits: 4 });
      document.getElementById('abcStatMin').textContent = min.toLocaleString('en-US', { minimumFractionDigits: 4, maximumFractionDigits: 4 });
      document.getElementById('abcStatStd').textContent = std.toLocaleString('en-US', { minimumFractionDigits: 4, maximumFractionDigits: 4 });

      const chartType = typeSelect.value;
      const chartLabel = seriesSelect.options[seriesSelect.selectedIndex].text;

      if (stockChart) stockChart.destroy();
      const ctx = document.getElementById('abcStockChart').getContext('2d');
      stockChart = new Chart(ctx, {
        type: chartType,
        data: {
          labels: filteredRows.map((r) => `Ngày ${r.day}`),
          datasets: [{
            label: chartLabel,
            data: vals,
            borderColor: '#1e3a8a',
            backgroundColor: chartType === 'bar' ? 'rgba(30, 58, 138, 0.65)' : 'rgba(30, 58, 138, 0.12)',
            borderWidth: 2,
            fill: chartType === 'line',
            tension: 0.25,
            pointRadius: filteredRows.length > 90 ? 0 : 2.5,
          }],
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: { legend: { display: true } },
        },
      });

      currentPage = 1;
      renderStockTable();
    }

    function renderStockTable() {
      const totalPages = Math.max(1, Math.ceil(filteredRows.length / pageSize));
      if (currentPage > totalPages) currentPage = totalPages;

      const startIdx = (currentPage - 1) * pageSize;
      const pageRows = filteredRows.slice(startIdx, startIdx + pageSize);

      tableBody.innerHTML = pageRows.map((r) => `
        <tr class="hover:bg-blue-50/40">
          <td class="py-2 px-3 font-bold text-blue-950">${r.day}</td>
          ${r.cols.map((c) => `<td class="py-2 px-3">${c.toFixed(2)}</td>`).join('')}
          <td class="py-2 px-3 font-bold text-amber-900">${r.mean7.toFixed(2)}</td>
        </tr>
      `).join('');

      pageLbl.textContent = `Trang ${currentPage} / ${totalPages}`;
    }

    startDayInput.addEventListener('input', () => (startDayLbl.textContent = startDayInput.value));
    endDayInput.addEventListener('input', () => (endDayLbl.textContent = endDayInput.value));
    updateBtn.addEventListener('click', () => {
      renderStockDashboard();
      showToast('Đã cập nhật bảng điều khiển cổ phiếu');
    });
    pagePrev.addEventListener('click', () => {
      if (currentPage > 1) { currentPage--; renderStockTable(); }
    });
    pageNext.addEventListener('click', () => {
      const totalPages = Math.max(1, Math.ceil(filteredRows.length / pageSize));
      if (currentPage < totalPages) { currentPage++; renderStockTable(); }
    });

    renderStockDashboard();

    // -----------------------------------------------------------------------
    // 4. Chương 4: Hồi quy dự đoán BMI & Cholesterol
    // -----------------------------------------------------------------------
    const hpAge = document.getElementById('hpAge');
    const hpWeight = document.getElementById('hpWeight');
    const hpHeight = document.getElementById('hpHeight');
    const hpCalcBtn = document.getElementById('hpCalcBtn');
    const hpBmiVal = document.getElementById('hpBmiVal');
    const hpBmiStatus = document.getElementById('hpBmiStatus');
    const hpCholVal = document.getElementById('hpCholVal');

    function calcHealthMetrics() {
      const age = parseFloat(hpAge.value) || 35;
      const weight = parseFloat(hpWeight.value) || 60;
      const heightM = (parseFloat(hpHeight.value) || 165) / 100;

      const bmi = weight / (heightM * heightM);
      // Công thức hồi quy minh họa: Chol ≈ 115 + 0.85 * age + 3.1 * bmi
      const chol = 115 + 0.85 * age + 3.1 * bmi;

      let status = 'Bình thường';
      if (bmi < 18.5) status = 'Thiếu cân';
      else if (bmi >= 25 && bmi < 30) status = 'Thừa cân';
      else if (bmi >= 30) status = 'Béo phì';

      hpBmiVal.textContent = bmi.toFixed(2);
      hpBmiStatus.textContent = `Phân loại: ${status}`;
      hpCholVal.textContent = `${chol.toFixed(1)} mg/dL`;
    }

    hpCalcBtn.addEventListener('click', () => {
      calcHealthMetrics();
      showToast('Đã tính toán BMI và dự đoán Cholesterol');
    });
    calcHealthMetrics();

    const regCtx = document.getElementById('healthRegChart').getContext('2d');
    const bmiSamples = [17.5, 19.5, 21.5, 23.5, 25.5, 27.5, 29.5];
    new Chart(regCtx, {
      type: 'line',
      data: {
        labels: bmiSamples.map((b) => `BMI ${b}`),
        datasets: [{
          label: 'Cholesterol dự đoán (mg/dL, tuổi = 35)',
          data: bmiSamples.map((b) => +(115 + 0.85 * 35 + 3.1 * b).toFixed(1)),
          borderColor: '#b45309',
          backgroundColor: 'rgba(180, 83, 9, 0.15)',
          borderWidth: 2.5,
          tension: 0.2,
          fill: true,
        }],
      },
      options: { responsive: true, maintainAspectRatio: false },
    });

    // -----------------------------------------------------------------------
    // 5. Chương 5: Kinh tế vĩ mô Việt Nam (GDP vs Lạm phát)
    // -----------------------------------------------------------------------
    const macroCtx = document.getElementById('macroChart').getContext('2d');
    new Chart(macroCtx, {
      type: 'line',
      data: {
        labels: ['2016', '2017', '2018', '2019', '2020', '2021', '2022', '2023', '2024', '2025'],
        datasets: [
          {
            label: 'Tăng trưởng GDP (%)',
            data: [6.21, 6.81, 7.08, 7.02, 2.91, 2.58, 8.02, 5.05, 7.09, 7.10],
            borderColor: '#1e3a8a',
            backgroundColor: 'rgba(30, 58, 138, 0.12)',
            borderWidth: 2.5,
            tension: 0.25,
          },
          {
            label: 'Lạm phát CPI bình quân (%)',
            data: [2.66, 3.53, 3.54, 2.79, 3.23, 1.84, 3.15, 3.25, 3.63, 3.80],
            borderColor: '#b45309',
            backgroundColor: 'rgba(180, 83, 9, 0.12)',
            borderWidth: 2.5,
            tension: 0.25,
          },
        ],
      },
      options: { responsive: true, maintainAspectRatio: false },
    });
    
  </script>
</body>
</html>
"""
    return HTMLResponse(content=html_content)
